'use strict';
const assert = require('node:assert/strict');
const {test} = require('node:test');
const {runAttempt, usageBudget, plan} = require('./index.cjs');
const {validate} = require('../validate.cjs');
const registry = require('../contracts.json');
const r = (overrides = {}) => ({input_tokens: 0, output_tokens: 0, api_usd_micros: 0,
  cpu_ms: 0, human_ms: 0, ...overrides});
const offline = () => ({episode_id: 'bikes-demo', mode: 'offline', max_attempts_per_stage: 2,
  caps: r({input_tokens: null, output_tokens: null, cpu_ms: null, human_ms: null}),
  api_authorization_ref: null});
const authorized = () => ({...offline(), mode: 'authorized', api_authorization_ref: 'fixture-only',
  caps: {...offline().caps, api_usd_micros: 100}});
const req = (attempt_id, kind = 'local', upper = r(), stage = 'script') =>
  ({stage, attempt_id, kind, upper});
const api = (key, upper = 100) => req(key, 'api', r({api_usd_micros: upper, input_tokens: 20, output_tokens: 20}));
function fixture(policy = offline()) {
  const events = [];
  let calls = 0;
  const append = async (e, expected) => {assert.equal(events.length, expected, 'stale journal'); events.push(e);};
  const run = (request, actual = r(), outcome = 'ok', overrides = {}) => runAttempt({policy, events,
    request, append, execute: async () => {calls++; return {outcome, actual};}, ...overrides});
  const budget = () => usageBudget({policy, events, revision: 1, synthetic: true});
  return {events, run, budget, count: () => calls, append};
}

test('cache hit records lookup time, not the original production spend or token count', async () => {
  const f = fixture();
  assert.equal((await f.run(req('cache-a', 'cache'), r({cpu_ms: 2, human_ms: 1200}))).status, 'recorded');
  const {episode, stages} = f.budget().payload.totals;
  assert.equal(episode.cache_hits, 1);
  assert.equal(episode.cache_reads, 1);
  assert.deepEqual(episode.actual, r({cpu_ms: 2, human_ms: 1200}));
  assert.deepEqual(stages.script, episode);
});
test('cache replay after a serialized restart does not call again or count twice', async () => {
  const f = fixture(), a = req('cache-a', 'cache');
  await f.run(a);
  const snapshot = JSON.parse(JSON.stringify(f.events));
  assert.equal((await f.run(a, r(), 'ok', {events: snapshot, execute: assert.fail})).status, 'duplicate');
  assert.equal(f.events.length, 2);
  assert.equal(f.count(), 1);
  assert.equal(f.budget().payload.totals.episode.cache_hits, 1);
  await assert.rejects(f.run(req('cache-a')), /different request/);
});
test('unknown API cost remains null, retains known lower bound, and blocks next API call', async () => {
  const f = fixture(authorized());
  await f.run(api('spend-a', 20), r({api_usd_micros: 20, input_tokens: 4}));
  await f.run(api('spend-b', 40), r({api_usd_micros: null, input_tokens: 7}), 'failed');
  const totals = f.budget().payload.totals.episode;
  assert.equal(totals.actual.api_usd_micros, null);
  assert.equal(totals.known.api_usd_micros, 20);
  assert.equal(totals.unknown.api_usd_micros, 1);
  assert.equal(totals.actual.input_tokens, 11);
  const result = await f.run(req('spend-c', 'api', r({api_usd_micros: 1}), 'media'));
  assert.deepEqual(result, {status: 'blocked', reason: 'unknown_api_usd_micros'});
  assert.equal(f.count(), 2);
  assert.equal((await f.run(req('local-a','local',r(),'media'))).status, 'recorded');
});
test('offline blocks every API route before reservation and before callback', async () => {
  const f = fixture();
  assert.deepEqual(await f.run(api('spend-a'), r(), 'ok', {append: assert.fail, execute: assert.fail}),
    {status: 'blocked', reason: 'offline_api'});
  assert.equal(f.events.length, 0);
});
test('episode ceiling includes all stages; exact boundary allowed but extra spend denied', async () => {
  const f = fixture(authorized());
  await f.run(api('spend-a'), r({api_usd_micros: 100}));
  const x = req('another', 'api', r({api_usd_micros: 1}), 'media');
  assert.deepEqual(await f.run(x, r(), 'ok', {execute: assert.fail}),
    {status: 'blocked', reason: 'ceiling_api_usd_micros'});
  assert.equal(f.events.length, 2);
});
test('any configured non-monetary ceiling denies unknown or excessive requests', async () => {
  const p = offline();
  p.caps.cpu_ms = 10;
  const f = fixture(p);
  assert.equal((await f.run(req('unknown','local',r({cpu_ms:null})))).reason, 'unknown_cpu_ms');
  assert.equal((await f.run(req('large','local',r({cpu_ms:11})))).reason, 'ceiling_cpu_ms');
  await f.run(req('fit','local',r({cpu_ms:10})), r({cpu_ms: 10, human_ms: null}));
  assert.equal(f.budget().payload.totals.episode.actual.human_ms, null);
  assert.equal(f.count(), 1);
});
test('failed executions consume retry slots while cache reads do not', async () => {
  const f = fixture();
  await f.run(req('read','cache'));
  for (const a of ['first','second']) await f.run(req(a),r(),'failed');
  assert.equal((await f.run(req('first'), r(), 'ok', {execute: assert.fail})).status, 'duplicate');
  assert.equal((await f.run(req('third'))).reason, 'attempt_limit');
  await f.run(req('third','local',r(),'media'));
  const {episode, stages} = f.budget().payload.totals;
  assert.equal(episode.failed, 2);
  assert.equal(episode.attempts, 4);
  assert.equal(stages.script.attempts, 3);
  assert.equal(stages.media.attempts, 1);
});
test('a persistence failure prevents the callback', async () => {
  const f = fixture();
  await assert.rejects(f.run(req('first'), r(), 'ok', {append: async () => {throw Error('disk');}}), /disk/);
  assert.equal(f.count(), 0);
});
test('a concurrent stale start cannot reach its callback with compare-and-append', async () => {
  const f = fixture();
  const stale = structuredClone(f.events);
  const results = await Promise.allSettled([f.run(req('first')),
    f.run(req('second'), r(), 'ok', {events: stale})]);
  assert.deepEqual(results.map(x => x.status), ['fulfilled', 'rejected']);
  assert.match(results[1].reason.message, /stale journal/);
  assert.equal(f.count(), 1);
  assert.equal(f.events.length, 2);
});
test('crash or failed final append leaves unresolved reservation; never silently retries', async () => {
  for (const failure of ['execution', 'final_append']) {
    const f = fixture();
    await assert.rejects(f.run(req('first'), r(), 'ok', failure === 'execution' ?
      {execute: async () => {throw Error('crash');}} :
      {append: async(e,n) => {if (n === 1) throw Error('crash'); await f.append(e,n);}}), /crash/);
    const {episode} = f.budget().payload.totals;
    assert.equal(episode.pending, 1);
    assert.equal(episode.actual.cpu_ms, null);
    for (const key of ['first','second'])
      assert.equal((await f.run(req(key), r(), 'ok', {execute: assert.fail})).reason, 'unresolved_attempt');
  }
});
test('a measured provider overrun is preserved; further API work stops', async () => {
  const f = fixture(authorized());
  await f.run(api('over',30), r({api_usd_micros:110}));
  assert.equal(f.budget().payload.totals.episode.actual.api_usd_micros, 110);
  assert.equal((await f.run(api('next',1))).reason, 'ceiling_api_usd_micros');
});
test('contract accepts exact reconciled totals, rejects forged totals, binding, and incomplete journal', async () => {
  const f = fixture();
  await f.run(req('first'), r({cpu_ms: 7}));
  const doc = () => JSON.parse(JSON.stringify(f.budget()));
  assert.deepEqual(validate([doc()],registry),[]);
  for (const mutate of [
    d=>d.payload.totals.episode.actual.cpu_ms=0,
    d=>d.payload.policy.episode_id='other',
    d=>d.payload.events.shift(),
    d=>d.payload.events.push(d.payload.events[1]),
    d=>d.payload.ledger_version='2.0.0',
  ]) {
    const artifact = doc(); mutate(artifact);
    assert(validate([artifact], registry).some(x => x.includes('invalid budget usage')));
  }
  assert.deepEqual(validate([plan(require('./examples.json')[0])],registry),[]);
});
test('no API mode without external approval reference and finite ceiling', async () => {
  for (const p of [{...authorized(),api_authorization_ref:null},
      {...authorized(),caps:{...authorized().caps,api_usd_micros:null}}]) {
    await assert.rejects(fixture(p).run(api('spend-a'), r(), 'ok', {execute: assert.fail}), /external approval/);
  }
});
