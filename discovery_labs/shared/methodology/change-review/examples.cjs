"use strict";

// Fictional bicycles, not results from an episode.
function snapshots() {
  const ep = "bici";
  const id = x => ep + ":" + x;
  const make = (type, key, owner, payload) => ({
    schema_version: "1.0.0", artifact_type: type, artifact_id: id(key), episode_id: ep,
    revision: 1, owner, status: "draft", synthetic: true, payload,
  });
  const baseline = [make("dataset_profile", "dataset", "P01", {
    source: "fixture-v1", unit: "estación-día", fields: ["prestamos"], sample: [{ prestamos: 8 }],
    rights: "usable", limitations: ["ficticio"],
  })];
  for (const k of ["norte", "sur"]) {
    baseline.push(
      make("question", "q-" + k, "P02", { dataset_id: id("dataset"), question: "¿Qué día hubo más préstamos?",
        model_id: "orden", statistical_test: "descriptivo", baseline: "mediana", stage: "O1",
        e1: { criteria: { clarity: 1, interest: 1, contrast: 1, null_value: 1 }, reasons: ["ficticio"] } }),
      make("evidence", "e-" + k, "P03", { question_id: id("q-" + k), source: "fixture-" + k + "-v1",
        result: "8 préstamos", limitations: ["ficticio"], evidence_state: "provisional" }),
      make("claim", "c-" + k, "P03", { evidence_id: id("e-" + k), statement: "Se registraron 8 préstamos",
        epistemic_status: "preliminary", allowed_use: "internal" }),
      make("beat", "b-" + k, "P05", { claim_ids: [id("c-" + k)], promise: "Revisar la cifra",
        payoff: "8", start_s: 0, end_s: 10, timing: "estimated" }),
    );
  }
  const clone = () => structuredClone(baseline);
  const edit = (key, fn) => {
    const items = clone(), x = items.find(i => i.artifact_id === id(key));
    x.revision++;
    fn(x.payload);
    return items;
  };
  const editorial = edit("b-norte", p => { p.payoff = "Fueron ocho"; });
  const source = edit("e-norte", p => { p.source = "fixture-norte-v2"; });
  // Preserve the dependent pins intentionally: a stale evidence reference
  // must be flagged, not updated automatically.
  const scientific = clone();
  scientific.push(make("evidence", "e-nuevo", "P03", {
    question_id: id("q-norte"), source: "fixture-nueva-medición-v1",
    result: "El total ficticio depende de si se cuentan devoluciones",
    limitations: ["ficticio"], evidence_state: "provisional",
  }));
  return { baseline, editorial, source, scientific };
}

module.exports = { snapshots };
if (require.main === module) {
  const cases = snapshots(), key = process.argv[2];
  if (!Object.hasOwn(cases, key)) throw new Error("Usa: baseline | editorial | source | scientific");
  console.log(JSON.stringify(cases[key], null, 2));
}
