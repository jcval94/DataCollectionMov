'use strict';
const assert = require('node:assert/strict');

const units = ['input_tokens', 'output_tokens', 'api_usd_micros', 'cpu_ms', 'human_ms'];
const id = x => typeof x === 'string' && /^[a-z][a-z0-9-]*$/.test(x);
const count = x => Number.isSafeInteger(x) && x >= 0;
const obj = x => x !== null && typeof x === 'object' && !Array.isArray(x);
function exact(x, keys) {
  assert(obj(x) && Object.keys(x).length === keys.length &&
    keys.every(k => Object.hasOwn(x, k)), 'invalid record fields');
}
function resources(x) {
  exact(x, units);
  assert(units.every(k => x[k] === null || count(x[k])), 'invalid resource measurement');
  return x;
}
function policyOf(x) {
  exact(x, ['episode_id', 'mode', 'max_attempts_per_stage', 'caps', 'api_authorization_ref']);
  assert(id(x.episode_id) && ['offline', 'authorized'].includes(x.mode), 'invalid episode or mode');
  assert(count(x.max_attempts_per_stage) && x.max_attempts_per_stage > 0, 'invalid attempt limit');
  resources(x.caps);
  if (x.mode === 'offline') {
    assert(x.caps.api_usd_micros === 0 && x.api_authorization_ref === null, 'offline API ceiling must be zero');
  } else {
    assert(x.caps.api_usd_micros > 0 && typeof x.api_authorization_ref === 'string' &&
      x.api_authorization_ref.trim(), 'authorized mode needs a finite ceiling and external approval reference');
  }
  return x;
}
function requestOf(x) {
  exact(x, ['stage', 'attempt_id', 'kind', 'upper']);
  assert(id(x.stage) && id(x.attempt_id) && ['local', 'cache', 'api'].includes(x.kind), 'invalid attempt');
  resources(x.upper);
  assert(x.kind === 'api' ? x.upper.api_usd_micros > 0 : x.upper.api_usd_micros === 0, 'invalid cost bound');
  if (x.kind === 'cache') {
    assert(x.upper.input_tokens === 0 && x.upper.output_tokens === 0, 'cache reads do not generate tokens');
  }
  return x;
}
function sameRequest(a, b) {
  return a.kind === b.kind && units.every(k => a.upper[k] === b.upper[k]);
}
const keyOf = x => x.stage + ':' + x.attempt_id;
function actualOf(req, x) {
  exact(x, ['outcome', 'actual']);
  assert(['ok', 'failed'].includes(x.outcome), 'invalid outcome');
  resources(x.actual);
  if (req.kind !== 'api') assert(x.actual.api_usd_micros === 0, 'local work cannot incur API cost');
  if (req.kind === 'cache')
    assert(x.actual.input_tokens === 0 && x.actual.output_tokens === 0, 'cache read cannot generate tokens');
  return x;
}
function sum(attempts) {
  const records = [...attempts];
  const measured = records.filter(a => a.result);
  const actual = {}, known = {}, unknown = {};
  for (const k of units) {
    let lower = 0, missing = 0;
    for (const a of records) {
      const x = a.result ? a.result.actual[k] : null;
      if (x === null) missing++;
      else {
        lower += x;
        assert(Number.isSafeInteger(lower), 'resource sum exceeds integer precision');
      }
    }
    actual[k] = missing ? null : lower;
    known[k] = lower;
    unknown[k] = missing;
  }
  return {
    actual, known, unknown,
    attempts: records.length, pending: records.length - measured.length,
    failed: measured.filter(a => a.result.outcome === 'failed').length,
    cache_hits: measured.filter(a => a.request.kind === 'cache' && a.result.outcome === 'ok').length,
    cache_reads: records.filter(a => a.request.kind === 'cache').length,
  };
}
function admission(policy, attempts, x) {
  if (x.kind === 'api' && policy.mode === 'offline') return 'offline_api';
  if ([...attempts.values()].some(a => !a.result)) return 'unresolved_attempt';
  const executed = [...attempts.values()];
  if (x.kind !== 'cache' && executed.filter(a =>
    a.request.stage === x.stage && a.request.kind !== 'cache').length >= policy.max_attempts_per_stage) {
    return 'attempt_limit';
  }
  const totals = sum(executed);
  for (const k of units) {
    const cap = policy.caps[k];
    if (cap === null) continue;
    // Non-API work has a certified zero API bound and cannot increase unknown spend.
    if (k === 'api_usd_micros' && x.kind !== 'api') continue;
    if (totals.actual[k] === null || x.upper[k] === null) return 'unknown_' + k;
    if (x.upper[k] > cap - totals.actual[k]) return 'ceiling_' + k;
  }
  return null;
}
function replay(policy, events) {
  policyOf(policy);
  assert(Array.isArray(events), 'events must be an array');
  const attempts = new Map();
  for (const event of events) {
    assert(obj(event), 'invalid event');
    if (event.type === 'start') {
      exact(event, ['type', 'request']);
      const req = requestOf(event.request), key = keyOf(req);
      assert(!attempts.has(key) && !admission(policy, attempts, req), 'invalid reservation in ledger');
      attempts.set(key, {request: req});
    } else {
      exact(event, ['type', 'stage', 'attempt_id', 'result']);
      assert(event.type === 'finish', 'invalid event type');
      const attempt = attempts.get(keyOf(event));
      assert(attempt && !attempt.result && event.stage === attempt.request.stage &&
        event.attempt_id === attempt.request.attempt_id, 'completion without unique reservation');
      attempt.result = actualOf(attempt.request, event.result);
    }
  }
  return attempts;
}
function summarize(policy, events) {
  const attempts = [...replay(policy, events).values()];
  const stages = Object.create(null);
  for (const {request} of attempts) {
    if (!Object.hasOwn(stages, request.stage))
      stages[request.stage] = sum(attempts.filter(a => a.request.stage === request.stage));
  }
  return {episode: sum(attempts), stages};
}

// Single writer per episode. Append must durably persist and compare against
// the expected event count under the caller's exclusive episode lock.
async function runAttempt({policy, events, request, append, execute}) {
  policy = structuredClone(policy);
  events = structuredClone(events);
  request = requestOf(structuredClone(request));
  const attempts = replay(policy, events);
  const prior = attempts.get(keyOf(request));
  if (prior) {
    assert(sameRequest(prior.request, request), 'attempt ID reused with a different request');
    return prior.result ? {status: 'duplicate', result: prior.result} :
      {status: 'blocked', reason: 'unresolved_attempt'};
  }
  const reason = admission(policy, attempts, request);
  if (reason) return {status: 'blocked', reason};
  assert(typeof append === 'function' && typeof execute === 'function', 'append and execute required');
  await append({type: 'start', request: structuredClone(request)}, events.length);
  // If execution or final persistence throws, leave a pending reservation.
  // Never assume zero or repeat an uncertain side effect on restart.
  const result = actualOf(request, await execute(structuredClone(request)));
  await append({type: 'finish', stage: request.stage, attempt_id: request.attempt_id,
    result: structuredClone(result)}, events.length + 1);
  return {status: 'recorded', result};
}

module.exports = {summarize, runAttempt};
