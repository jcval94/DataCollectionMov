/* Domain-neutral selection adapter. A future shared inspector can replace this
 * without changing the event/URL contract. No domain fields are assumed. */
(function (root) {
  "use strict";
  function createSelection({ datasetId, observations, idOf = r => r.id,
    initialId = null, storage = null, eventTarget = null,
    readUrl = () => null, writeUrl = () => {}, source = "atlas" }) {
    const byId = new Map();
    for (const record of observations) {
      const id = idOf(record);
      if (typeof id !== "string" || !id || byId.has(id)) throw new Error("Invalid observation ID");
      byId.set(id, record);
    }
    const key = "adl:selection:v1:" + datasetId;
    let stored = null;
    try { stored = storage?.getItem(key); } catch (_) { /* privacy mode */ }
    let current = [readUrl(), stored, initialId, byId.keys().next().value].find(id => byId.has(id)) ?? null;
    const listeners = new Set();
    function select(id, { origin = source, emit = true } = {}) {
      if (!byId.has(id)) return false;
      const changed = current !== id;
      current = id;
      try { storage?.setItem(key, id); } catch (_) { /* file/storage blocked */ }
      writeUrl(id);
      if (changed) {
        for (const listener of listeners) listener(byId.get(id), id);
        if (emit && eventTarget) eventTarget.dispatchEvent(new CustomEvent("adl:observation-selected",
          { detail: { version: 1, datasetId, observationId: id, source: origin } }));
      }
      return true;
    }
    function receive(event) {
      const d = event.detail;
      if (d?.version === 1 && d.datasetId === datasetId) select(d.observationId, { origin: d.source, emit: false });
    }
    eventTarget?.addEventListener("adl:select-observation", receive);
    eventTarget?.addEventListener("adl:observation-selected", receive);
    return { select, getId: () => current, get: () => byId.get(current) ?? null,
      subscribe(listener) { listeners.add(listener); return () => listeners.delete(listener); },
      destroy() {
        eventTarget?.removeEventListener("adl:select-observation", receive);
        eventTarget?.removeEventListener("adl:observation-selected", receive);
        listeners.clear();
      } };
  }
  root.ADLObservationSelection = { createSelection };
})(globalThis);
