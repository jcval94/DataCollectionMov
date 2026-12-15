'use strict';
const assert=require('node:assert/strict');
const {demo,profiles,blind,arbitrate,pack,items,routes,catalog,diagnose}=require('./index.cjs');
const d=demo(), {scenes}=d;
assert.equal(d.outline.options.length,3);
assert.equal(d.review.findings.length,0);
assert.equal(d.finalPreview.every(x=>x.payoff==='bikes:s7'&&!x.publication),true);
assert.throws(()=>pack('final',items,scenes));
assert.throws(()=>pack('early',[{...items[0],title:'¡Esto causó todo!'},...items.slice(1)]));
assert.throws(()=>pack('early',[{...items[0],label:'<svg>?'},...items.slice(1)]));
assert.equal(blind(scenes,profiles[0]).screen.some(x=>'claim_ids' in x),false);
const reports=profiles.map((profile,i)=>({profile,id:'bikes:s1',quote:'ciudad inventada',reason:'simulación',fix:'rotular',severity:i?'clear':'critical'}));
assert.equal(arbitrate(reports,scenes).escalate.length,1);
assert.throws(()=>arbitrate([{...reports[0],quote:'texto oculto'}],scenes));
for(const a of catalog) {
 const card={synthetic:true,id:'a',question:'¿Cambio?',source:'sim',limit:'sin causalidad',payoff:'no distinguible',fit:[a.fit]};
 const input={question:card.question,cards:[card,{...card,id:'b',question:'¿Otra?'}]};
 assert.deepEqual(routes(input).excluded,['b']);
 assert.equal(routes({...input,cards:[{...card,status:'blocked'}]}).options.length,0);
 assert.equal(routes({...input,cards:[{...card,fit:'nothidden'}]}).options.length,0);
 assert.equal(routes({...input,cards:[{...card,synthetic:false}]}).options.length,0);
 assert.equal(routes(input).options.length,1);
 assert.equal(routes({...input,cards:[]}).options.length,0);
 if(a.fit==='race')assert.equal(routes({...input,sensitive:true}).options.length,0);
}
// Predefined threshold: detect every seeded defect and leave the clean fixture unflagged.
const cases=[
 [0,{},null],[2,{text:'La heterocedasticidad del estimador'},'load'],
 [6,{close:null},'unpaid'],[5,{text:'Eso causó el cambio'},'certainty'],
 [4,{claim_ids:['alien']},'trace'],[7,{cta:false},'cta'],[3,{text:scenes[2].text},'repeat']
];
let base=0,skill=0;
for(const [i,change,target] of cases){
 const copy=structuredClone(scenes);
 Object.assign(copy[i],change);
 const result=diagnose(copy,['bikes:c1']);
 const expected=Boolean(target);
 base+=copy.some(s=>!s.text||!s.visual)===expected;
 skill+=expected?result.findings.some(f=>f.code===target):!result.findings.length;
}
assert.equal(skill,cases.length);
console.log(JSON.stringify({cases:cases.length,baselinePresence:base,skill,catalog:catalog.length}));
