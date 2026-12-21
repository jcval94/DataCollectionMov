"use strict";

const fs = require("node:fs");
const crypto = require("node:crypto");
const registry = require("../contracts.json");
const { validate } = require("../validate.cjs");

// Canonical JSON for input order/key-order independence; array order within
// artifacts (locution, claim list, etc.) is kept as meaningful.
function canonical(value) {
  if (Array.isArray(value)) return "[" + value.map(canonical).join(",") + "]";
  if (value !== null && typeof value === "object") {
    return "{" + Object.keys(value).sort().map(k => JSON.stringify(k) + ":" + canonical(value[k])).join(",") + "}";
  }
  return JSON.stringify(value);
}

const label = (id, item) => ({ id, revision: item?.revision ?? null });
const science = new Set(["dataset_profile", "evidence", "claim"]);
const editorial = new Set(["beat", "visual", "packaging", "media", "metric"]);
const order = (a, b) => a < b ? -1 : a > b ? 1 : 0;

function readSnapshot(items, side) {
  // Keep the existing exchange validator strict. Only unresolved contracts
  // are allowed through for diagnostics; they cannot be treated as a pass.
  if (!Array.isArray(items) || items.some(x => !x || typeof x !== "object" || Array.isArray(x))) {
    throw new Error(side + ": se esperaba un arreglo de artefactos.");
  }
  const errors = validate(items, registry).filter(s => !s.startsWith("bad reference "));
  if (errors.length) throw new Error(side + ": " + errors.join("; "));
  if (new Set(items.map(x => x.episode_id)).size !== 1 || new Set(items.map(x => x.synthetic)).size !== 1) {
    throw new Error(side + ": usa un solo episodio y un solo modo sintético por snapshot.");
  }
  const byId = new Map(items.map(x => [x.artifact_id, x]).sort(([a], [b]) => order(a, b)));
  const issues = [];
  const reverse = new Map();
  for (const [id, x] of byId) {
    for (const [field, type] of Object.entries(registry.references[x.artifact_type] ?? {})) {
      const vals = Array.isArray(x.payload[field]) ? x.payload[field] : [x.payload[field]];
      for (const to of vals) {
        if (typeof to !== "string" || !to.trim()) {
          issues.push({ side, artifact: label(id, x), field, reason: "invalid_target_id" });
          continue;
        }
        const pinned = Object.hasOwn(x.ref_revisions ?? {}, to) ? x.ref_revisions[to] : 1;
        const target = byId.get(to);
        let reason;
        if (!target) reason = "missing_target";
        else if (to === id || (type !== "*" && target.artifact_type !== type) ||
                 (type === "*" && target.artifact_type === "evaluation")) reason = "incompatible_target";
        else if (target.status === "blocked" && x.status !== "blocked") reason = "blocked_target";
        else if (target.revision !== pinned) reason = "stale_or_invalid_pin";
        if (reason) issues.push({ side, artifact: label(id, x), field, target: label(to, target), pinned, reason });
        // Preserve the declared edge even if unresolved: its dependents
        // still belong in the manual review set, not in the unaffected set.
        if (!reverse.has(to)) reverse.set(to, new Set());
        reverse.get(to).add(id);
      }
    }
  }
  const fingerprint = crypto.createHash("sha256").update(canonical([...byId.values()])).digest("hex");
  return { byId, issues, reverse, fingerprint, episode: items[0].episode_id, synthetic: items[0].synthetic };
}

function changedFields(a, b) {
  if (!a || !b) return ["artifact"];
  const diff = (l, r) => [...new Set([...Object.keys(l), ...Object.keys(r)])]
    .sort().filter(k => canonical(l[k]) !== canonical(r[k]));
  return [
    ...diff(a, b).filter(k => k !== "payload"),
    ...diff(a.payload, b.payload).map(k => "payload." + k),
  ];
}

function compare(before, after) {
  const old = readSnapshot(before, "before");
  const now = readSnapshot(after, "after");
  if (now.episode !== old.episode || now.synthetic !== old.synthetic) throw new Error("Los snapshots deben representar el mismo episodio y modo.");
  const ids = [...new Set([...old.byId.keys(), ...now.byId.keys()])].sort();
  const changes = [];
  const issues = [...old.issues, ...now.issues];
  const affected = new Map();
  const record = (id, root, path, gates, reason) => {
    const a = old.byId.get(id), b = now.byId.get(id);
    if (!a && !b) return;
    if (!affected.has(id)) affected.set(id, { id, type: (b ?? a).artifact_type, before: a?.revision ?? null,
      after: b?.revision ?? null, reviews: new Set(), reasons: [] });
    const item = affected.get(id);
    gates.forEach(g => item.reviews.add(g));
    item.reasons.push({ root, path, reason });
  };
  const propagate = (root, review) => {
    const queue = [[root]];
    const seen = new Set([root]);
    for (let i = 0; i < queue.length; i++) {
      const path = queue[i], id = path.at(-1), type = (now.byId.get(id) ?? old.byId.get(id))?.artifact_type;
      const gates = review === "manual" ?
        (editorial.has(type) ? ["E3", "manual"] : ["manual"]) :
        path.length === 1 ?
          (review === "question" ? ["E1", "HF_scope"] : review === "science" ? ["E2", "HF_scope"] : ["E3"]) :
          editorial.has(type) ? ["E3"] :
            ((review === "science" || review === "question") && science.has(type)) ? ["E2", "HF_scope"] : ["manual"];
      record(id, root, path, gates, review);
      for (const next of [...new Set([...(old.reverse.get(id) ?? []), ...(now.reverse.get(id) ?? [])])].sort()) {
        if (!seen.has(next)) { seen.add(next); queue.push([...path, next]); }
      }
    }
  };

  for (const id of ids) {
    const a = old.byId.get(id), b = now.byId.get(id), type = (b ?? a).artifact_type;
    const fields = changedFields(a, b);
    if (!fields.length) continue;
    const kind = !a ? "added" : !b ? "removed" : "changed";
    const contractFlag = a && b && (b.revision <= a.revision || a.artifact_type !== b.artifact_type);
    const review = type === "question" ? "question" : science.has(type) ? "science" : editorial.has(type) ? "editorial" : "manual";
    changes.push({ id, type, before: a?.revision ?? null, after: b?.revision ?? null, kind, fields });
    propagate(id, contractFlag || !b ? "manual" : review);
    if (contractFlag) issues.push({ side: "after", artifact: label(id, b), reason: "revision_not_advanced_or_type_changed" });
    // A removed scientific artifact still requires triage for the related
    // scientific/scene gates, in addition to manual review of its dependents.
    if (!b && review !== "manual") propagate(id, review);
  }
  for (const issue of issues) propagate(issue.artifact.id, "manual");
  const review = [...affected.values()].sort((a, b) => order(a.id, b.id)).map(x => ({
    ...x, reviews: [...x.reviews].sort(),
    reasons: [...new Map(x.reasons.map(r => [canonical(r), r])).values()],
  }));
  return {
    report_version: "1.0.0", episode_id: now.episode, synthetic: now.synthetic,
    inputs: { before_sha256: old.fingerprint, after_sha256: now.fingerprint },
    status: issues.length ? "manual_review_required" : changes.length ? "review_required" : "no_change",
    changes, review, issues, unaffected_in_snapshot: ids.filter(id => !affected.has(id)),
    policy: {
      E1: "Revisar versión, potencial y viabilidad de la pregunta; no reutilizar resultados para simular E1.",
      E2: "Versionar tarjeta y revisar evidencia/límites. Confirmar materialidad antes de volver a puntuar.",
      E3: "Revisar escena/visual y transiciones; si cambia la promesa, incluir apertura y desenlace.",
      HF_scope: "Consultar checkpoints vigentes; si el caso ya estaba cerrado, aplicar la política de reapertura solo ante evidencia material. No autoriza ni declara reapertura, aprobación o producción.",
      manual: "Resolver con la fuente canónica; el informe no sustituye decisiones humanas.",
    },
  };
}

module.exports = { compare };

if (require.main === module) {
  try {
    const args = process.argv.slice(2);
    if (args.length !== 2) throw new Error("Uso: node change-review/index.cjs BEFORE.json AFTER.json");
    const [before, after] = args.map(p => JSON.parse(fs.readFileSync(p, "utf8")));
    const result = compare(before, after);
    console.log(JSON.stringify(result, null, 2));
    if (result.issues.length) process.exitCode = 1;
  } catch (err) {
    console.error(err.message);
    process.exitCode = 2;
  }
}
