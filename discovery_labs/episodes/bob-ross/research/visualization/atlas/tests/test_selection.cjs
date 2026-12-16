/* Synthetic fixture from a different domain: no Ross fields or IDs. */
const test=require("node:test"),assert=require("node:assert/strict");
require("../../../../../../shared/visualization/observation-selection.js");
test("selection uses configurable IDs, URL then storage, events without loops, and no invalid IDs",()=>{
  const storage=new Map([["adl:selection:v1:orders","order-2"]]);
  const store={getItem:k=>storage.get(k),setItem:(k,v)=>storage.set(k,v)};
  const target=new EventTarget(),observations=[{order:"order-1",cost:100},{order:"order-2",cost:200}];
  let url="order-1",updates=0,external=0;
  const params={datasetId:"orders",observations,idOf:r=>r.order,storage:store,eventTarget:target,readUrl:()=>url,writeUrl:v=>url=v};
  const a=ADLObservationSelection.createSelection(params), b=ADLObservationSelection.createSelection(params);
  assert.equal(a.get().cost,100);
  a.subscribe(()=>updates++);target.addEventListener("adl:observation-selected",()=>external++);
  assert.equal(a.select("invalid"),false);
  assert.equal(a.select("order-2"),true);
  assert.equal(b.get().cost,200);assert.equal(updates,1);assert.equal(external,1);assert.equal(url,"order-2");
  target.dispatchEvent(new CustomEvent("adl:select-observation",{detail:{version:1,datasetId:"other",observationId:"order-1"}}));
  assert.equal(a.getId(),"order-2");
  target.dispatchEvent(new CustomEvent("adl:select-observation",{detail:{version:1,datasetId:"orders",observationId:"order-1"}}));
  assert.equal(a.getId(),"order-1");assert.equal(b.getId(),"order-1");assert.equal(external,1);
  a.destroy();b.destroy();
  const restored=ADLObservationSelection.createSelection({...params,readUrl:()=>"invalid"});
  assert.equal(restored.getId(),"order-1");
  assert.throws(()=>ADLObservationSelection.createSelection({...params,observations:[observations[0],observations[0]]}));restored.destroy();
});
