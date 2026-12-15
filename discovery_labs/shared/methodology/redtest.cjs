"use strict";
// Independent boundary mutations. One defect per cloned, otherwise valid exchange.
// Run from this directory with node redtest.cjs.
const assert = require("node:assert/strict");
const {validate,selfTest} = require("./validate.cjs");
const registry = require("./contracts.json");
const fixtures = require("./fixtures.json");
let full;
selfTest(registry, fixtures, b=>{full=b});
assert.ok(full && full.length>fixtures.length);
const results=[];
function probe(name, edit, expected="reject") {
  const bundle=structuredClone(full);
  const get=id=>bundle.find(x=>x.artifact_id==="paint:"+id);
  edit(get,bundle);
  let outcome;
  try {
    const errors=validate(bundle,registry);
    outcome=Array.isArray(errors) ? (errors.length?"reject":"accept") : "malformed response";
  } catch(error) {
    outcome="threw "+error.name;
  }
  results.push({name,expected,outcome,pass:expected===outcome});
}
probe("intact exchange",()=>{},"accept");
probe("order independence",(_,b)=>b.reverse(),"accept");
probe("empty exchange",(_,b)=>b.splice(0));
probe("ID without string conversion",g=>g("dataset").artifact_id={toString:null});
probe("type without string conversion",g=>g("dataset").artifact_type={toString:null});
probe("ID hidden in array",g=>g("dataset").artifact_type=["dataset_profile"]);
probe("blank source",g=>g("dataset").payload.source=" \t");
probe("duplicate field",g=>g("dataset").payload.fields.push("tree"));
probe("undeclared sample column",g=>g("dataset").payload.sample[0].other=0);
probe("null row",g=>g("dataset").payload.sample[0]=null);
probe("non-string limitation",g=>g("dataset").payload.limitations=[{}]);
probe("blank blocker",(_,b)=>b.find(x=>x.status==="blocked").blocked_reason=" ");
probe("invented approval",g=>Object.assign(g("dataset"),{status:"approved",synthetic:false,approval_ref:"fiction"}));
probe("self validation",g=>g("q1").status="validated");
probe("stale reference",g=>g("dataset").revision=2);
probe("correct pin",g=>{
  g("dataset").revision=2;
  for(const id of ["q1","ep1"]) g(id).ref_revisions={"paint:dataset":2};
},"accept");
probe("blank trigger",g=>Object.assign(g("q1").payload,{stage:"O2",trigger:" "}));
probe("empty E1",g=>g("q1").payload.e1={});
probe("malformed E1",g=>g("q1").payload.e1.criteria={one:1,two:1,three:1,four:[1]});
probe("mixed provenance",g=>g("c1").synthetic=false);
probe("no evidence",g=>g("c1").payload.evidence_id=" ");
probe("no claims",g=>g("b1").payload.claim_ids=[]);
probe("duplicate claims",g=>g("b1").payload.claim_ids.push("paint:c1"));
probe("self evaluation",g=>g("eval1").payload.target_id="paint:eval1");
probe("nested score",g=>g("eval1").payload.criteria={clarity:{score:1}});
probe("unknown rights",g=>Object.assign(g("m1").payload,{rights:"unknown",automatic_use:true}));
// Robustness only: even an invalid object with no string conversion must
// produce diagnostics instead of crashing the caller. Not a semantic oracle.
let mutations=0;
for(const item of full) for(const object of [item,item.payload]) {
  for(const key of Object.keys(object)){
    const previous=object[key];
    try {
      for(const substitute of [{toString:null},[{toString:null}],null,false,{},[],1]){
        mutations++;
        object[key]=substitute;
        assert.ok(Array.isArray(validate(full,registry)));
      }
    } finally { object[key]=previous; }
  }
}
console.log(JSON.stringify({mutations,passed:results.filter(x=>x.pass).length,total:results.length,failures:results.filter(x=>!x.pass)},null,2));
if(results.some(x=>!x.pass))process.exitCode=1;
