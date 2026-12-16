"use strict";
const test=require("node:test"), assert=require("node:assert/strict");
const fs=require("node:fs"), path=require("node:path");
const visual=require("../adl-visual.js");
const read=(domain,file)=>JSON.parse(fs.readFileSync(path.join(__dirname,"../fixtures",domain,file)));
function config(domain,index=0) {
  const data=read(domain,"data.json").charts[index];
  const chart=read(domain,"manifest.json").charts[index];
  return {...data,chart};
}
test("five families transfer across commerce and mobility",()=>{
  const types=[];
  for(const d of ["commerce","mobility"])for(const [i] of read(d,"data.json").charts.entries()){
    const c=visual.normalize(config(d,i)); types.push(c.spec.type);
    assert.ok(c.views.length);
    assert.ok(c.views.every(v=>v.context.denominator && Number.isInteger(v.context.n)));
  }
  assert.deepEqual(types,["line","bar","interval","heatmap","scatter"]);
});
test("projection strips undeclared source fields before export",()=>{
  const c=visual.normalize(config("mobility"));
  assert.equal(Object.hasOwn(c.views[0].rows[0],"private_test_marker"),false);
  assert.doesNotMatch(visual.toCSV(c.views[0].rows,c.fields),/NOT_FOR_BROWSER|private_test_marker/);
  assert.doesNotMatch(fs.readFileSync(path.join(__dirname,"../fixtures/mobility/index.html"),"utf8"),/NOT_FOR_BROWSER|private_test_marker/);
});
test("CSV keeps signed numeric values, zeros, nulls and quoted text; guards formulas",()=>{
  const f=[{key:"id"},{key:"x"},{key:"note"}];
  const r=[{id:"a",x:-2,note:'a,"b"\nc'},{id:"b",x:0,note:" =1+2"},{id:"c",x:null,note:"@malicious"}];
  const csv=visual.toCSV(r,f);
  assert.equal(csv,'id,x,note\r\na,-2,"a,""b""\nc"\r\nb,0,\' =1+2\r\nc,,\'@malicious\r\n');
});
test("stable scale and gaps across precomputed filters",()=>{
  const c=visual.normalize(config("commerce"));
  assert.deepEqual(visual.sharedDomain(c,["delta"],false,true),[-2,3]);
  assert.deepEqual(visual.lineSegments(c.views[0].rows,"period","delta").map(s=>s.map(r=>r.id)),[["t1","t2"],["t4","t5"]]);
  assert.equal(c.views[0].context.n,24);assert.equal(c.views[1].context.n,8);
  assert.equal(c.views[2].rows.length,0);
});
test("negative bars include origin; neutral center and missing heatmap are different",()=>{
  assert.deepEqual(visual.domain([-4,5],{zero:true}),[-4,5]);
  assert.deepEqual(visual.domain([-4,-2],{zero:true}),[-4,0]);
  assert.notEqual(visual.cellColor(0,1,0,2),visual.cellColor(null,1,0,2));
  assert.notEqual(visual.cellColor(1,1,0,2),visual.cellColor(0,1,0,2));
});
test("duplicate IDs and non-scalar/nonfinite values rejected",()=>{
  const fields=[{key:"id"},{key:"v"}];
  for(const rows of [[{id:"a",v:1},{id:"a",v:2}],[{id:"a",v:NaN}],[{id:"a",v:Infinity}],[{id:"a",v:{}}],[{id:"",v:0}]])
    assert.throws(()=>visual.projectRows(rows,fields));
});
test("complete context per filter and exact initial context",()=>{
  let c=config("commerce");delete c.views[1].context.denominator;
  assert.throws(()=>visual.normalize(c),/contexto completo/);
  c=config("commerce");c.views[0].context.n=99;
  assert.throws(()=>visual.normalize(c),/no coincide/);
  c=config("commerce");c.views[1].context.n=0;
  assert.throws(()=>visual.normalize(c),/n=0/);
});
test("rights and unsupported chart types fail closed",()=>{
  let c=config("commerce");c.chart.rights_status="BLOCKED";
  assert.throws(()=>visual.normalize(c),/Derechos/);
  c=config("commerce");c.spec.type="pie";
  assert.throws(()=>visual.normalize(c),/no soportado/);
  c=config("commerce");c.chart.type="scatter";
  assert.throws(()=>visual.normalize(c),/no coincide/);
});
test("invalid interval and absent bounds",()=>{
  let c=config("commerce",2);
  c.views[0].rows[0].lo=2;
  assert.throws(()=>visual.normalize(c),/Intervalo inválido/);
  c=config("commerce",2);c.views[0].rows[0].hi=null;
  assert.throws(()=>visual.normalize(c),/Intervalo inválido/);
  c=config("commerce",2);assert.equal(visual.normalize(c).views[0].rows[2].lo,null);
});
test("line x ascending, heatmap coordinates unique, numerical fields typed",()=>{
  let c=config("commerce");c.views[0].rows[1].period=1;
  assert.throws(()=>visual.normalize(c),/ascendente/);
  c=config("mobility");c.views[0].rows[1].destination="Centro";
  assert.throws(()=>visual.normalize(c),/Celda duplicada/);
  c=config("mobility");c.views[0].rows[0].lift="0";
  assert.throws(()=>visual.normalize(c),/numérico inválido/);
});
test("inspector cannot access undeclared fields",()=>{
  const c=config("mobility");c.inspectorFields.push("private_test_marker");
  assert.throws(()=>visual.normalize(c),/no autorizados/);
});
test("normalized data independent of caller mutations",()=>{
  const c=config("commerce"), n=visual.normalize(c);
  c.views[0].rows[0].delta=99;c.fields[0].label="mutation";c.chart.title="bad";
  assert.equal(n.views[0].rows[0].delta,-2);assert.notEqual(n.fields[0].label,"mutation");assert.notEqual(n.chart.title,"bad");
});
test("JSON export preserves the active view's denominator, provenance and whitelist",()=>{
  const c=visual.normalize(config("mobility"));
  const e=JSON.parse(visual.exportView(c,c.views[1]));
  assert.equal(e.context.n,20);
  assert.equal(e.view_id,"morning");
  assert.equal(e.rows[0].lift,0);assert.equal(e.rows[3].lift,null);
  assert.equal(e.chart.dataset_hash,c.chart.dataset_hash);
  assert.equal(Object.hasOwn(e.rows[0],"private_test_marker"),false);
});
