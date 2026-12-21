"use strict";
const assert = require("node:assert/strict");
const test = require("node:test");
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");
const { spawnSync } = require("node:child_process");
const { compare } = require("./index.cjs");
const { snapshots } = require("./examples.cjs");
const find = (bundle, id) => bundle.find(x => x.artifact_id === "bici:" + id);
const reviews = report => report.review.map(x => [x.id, x.reviews]);

test("editorial wording marks only its scene E3, not science", () => {
  const { baseline, editorial } = snapshots();
  const r = compare(baseline, editorial);
  assert.deepEqual(reviews(r), [["bici:b-norte", ["E3"]]]);
  assert.deepEqual(r.changes[0].fields, ["revision", "payload.payoff"]);
  assert.equal(r.status, "review_required");
});

test("source correction reaches claim and scene, stale pins fail closed", () => {
  const { baseline, source } = snapshots();
  const r = compare(baseline, source);
  assert.deepEqual(reviews(r), [
    ["bici:b-norte", ["E3", "manual"]],
    ["bici:c-norte", ["E2", "HF_scope", "manual"]],
    ["bici:e-norte", ["E2", "HF_scope"]],
  ]);
  assert(r.review[0].reasons.some(x => x.path.join("/") === "bici:e-norte/bici:c-norte/bici:b-norte"));
  assert.deepEqual(r.issues.map(x => [x.reason, x.pinned, x.target.revision]), [["stale_or_invalid_pin", 1, 2]]);
  assert(r.unaffected_in_snapshot.includes("bici:b-sur"));
  const { affected } = require("../science/index.cjs");
  assert.deepEqual(r.review.map(x => x.id), affected(baseline, "bici:e-norte").sort());
  assert.equal(r.status, "manual_review_required");
});

test("new scientific evidence is not silently included in existing scenes", () => {
  const { baseline, scientific } = snapshots();
  const r = compare(baseline, scientific);
  assert.deepEqual(reviews(r), [["bici:e-nuevo", ["E2", "HF_scope"]]]);
  assert.equal(r.changes[0].kind, "added");
  assert.deepEqual(scientific, snapshots().scientific);
  assert(!Object.hasOwn(r, "approval"));
});

test("identical repeat and reordered snapshot create no work", () => {
  const { baseline } = snapshots();
  const reordered = baseline.slice().reverse().map(x => Object.fromEntries(Object.entries(x).reverse()));
  const r = compare(baseline, reordered);
  assert.equal(r.status, "no_change");
  assert.equal(r.inputs.before_sha256, r.inputs.after_sha256);
  assert.deepEqual(r.changes, []);
  assert.deepEqual(r.review, []);
});

test("updated question produces E1 and the dependent evidence requires rechecking", () => {
  const { baseline } = snapshots();
  const after = structuredClone(baseline), q = find(after, "q-norte");
  q.revision++; q.payload.question = "¿En qué semana se prestaron más bicicletas de montaña?";
  const r = compare(baseline, after);
  assert.deepEqual(r.review.find(x => x.id === q.artifact_id).reviews, ["E1", "HF_scope"]);
  assert(r.review.find(x => x.id === "bici:e-norte").reviews.includes("E2"));
});

test("missing dependencies are surfaced even on repeated inputs; old edges survive deletion", () => {
  const { baseline } = snapshots();
  const after = baseline.filter(x => x.artifact_id !== "bici:e-norte");
  assert.equal(compare(after, after).status, "manual_review_required");
  const r = compare(baseline, after);
  assert.equal(r.changes[0].kind, "removed");
  assert(r.issues.some(x => x.reason === "missing_target"));
  assert(r.review.some(x => x.id === "bici:b-norte"));
});

test("unversioned edits are not approved, even if no declared pins break", () => {
  const { baseline, editorial } = snapshots();
  find(editorial, "b-norte").revision = 1;
  assert.equal(compare(baseline, editorial).issues[0].reason, "revision_not_advanced_or_type_changed");
});

test("a local report never accepts an asserted human approval or duplicate ID", () => {
  const { baseline } = snapshots();
  const after = structuredClone(baseline);
  find(after, "c-norte").approval_ref = "not-authority";
  assert.throws(() => compare(baseline, after), /approval authority/);
  assert.throws(() => compare(baseline, [baseline[0], ...baseline]), /duplicate id/);
  assert.throws(() => compare(baseline, [null]), /arreglo de artefactos/);
});

test("same declared source path but a changing fingerprint is still scientific", () => {
  const { baseline } = snapshots();
  const after = structuredClone(baseline), evidence = find(after, "e-norte");
  evidence.revision++;
  evidence.payload.source_version = "export-fixture-2";
  const r = compare(baseline, after);
  assert(r.changes[0].fields.includes("payload.source_version"));
  assert(r.review.some(x => x.id === "bici:b-norte" && x.reviews.includes("E3")));
});

test("CLI produces a parseable report and distinguishable exit codes", () => {
  const temp = fs.mkdtempSync(path.join(os.tmpdir(), "adl-review-"));
  try {
    const s = snapshots();
    for (const [key, val] of Object.entries(s)) fs.writeFileSync(path.join(temp, key + ".json"), JSON.stringify(val));
    const run = key => spawnSync(process.execPath, [path.join(__dirname, "index.cjs"),
      path.join(temp, "baseline.json"), path.join(temp, key + ".json")], { encoding: "utf8" });
    assert.equal(run("editorial").status, 0);
    const result = run("source");
    assert.equal(result.status, 1);
    assert.equal(JSON.parse(result.stdout).status, "manual_review_required");
    assert.equal(run("missing").status, 2);
  } finally { fs.rmSync(temp, { recursive: true, force: true }); }
});
