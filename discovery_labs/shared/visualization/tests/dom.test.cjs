"use strict";
// Minimal DOM double: exercise actual construction and event wiring, NOT layout,
// browser accessibility tree, downloads or pointer/device emulation.
const test=require("node:test"), assert=require("node:assert/strict");
const fs=require("node:fs"), path=require("node:path");
const visual=require("../adl-visual.js");
class El {
  constructor(tag){this.tag=tag;this.nodeType=1;this.children=[];this.attrs={};this.events={};
    this.classList={add:()=>{}};this.clientWidth=640;this.text="";this.value="";this.disabled=false;}
  setAttribute(k,v){this.attrs[k]=String(v);if(k==="value")this.value=String(v);}
  getAttribute(k){return this.attrs[k]??null;}
  append(...children){this.children.push(...children);}
  replaceChildren(...children){this.children=children;this.text="";}
  set textContent(v){this.text=String(v);this.children=[];}
  get textContent(){return this.text+this.children.map(c=>c.textContent).join("");}
  addEventListener(k,f){(this.events[k]??=[]).push(f);}
  dispatchEvent(e){for(const f of this.events[e.type]??[])f(e);}
  querySelectorAll(selector){assert.equal(selector,"[data-mark-id]");return walk(this).filter(e=>e.getAttribute("data-mark-id")!==null);}
}
function walk(root){return [root,...root.children.flatMap(walk)];}
const find=(root,predicate)=>{const el=walk(root).find(predicate);assert.ok(el,"element not found");return el;};
const ofClass=(root,klass)=>find(root,e=>(e.getAttribute("class")||"").split(" ").includes(klass));
const mark=(root,id)=>find(root,e=>e.getAttribute("data-mark-id")===id);
const button=(root,label)=>find(root,e=>e.tag==="button"&&e.textContent===label);
const fire=(el,type,extra={})=>el.dispatchEvent({type,preventDefault(){},...extra});
const config=(domain,i)=>{
  const folder=path.join(__dirname,"../fixtures",domain);
  const data=JSON.parse(fs.readFileSync(path.join(folder,"data.json"))).charts[i];
  return {...data,chart:JSON.parse(fs.readFileSync(path.join(folder,"manifest.json"))).charts[i]};
};
global.document={createElement:tag=>new El(tag),createElementNS:(_,tag)=>new El(tag)};
global.CustomEvent=class {constructor(type,options){this.type=type;Object.assign(this,options);}};
test("all five renderers mount actual SVG and table DOM across both fixture domains",()=>{
  for(const [domain,count] of [["commerce",3],["mobility",2]])for(let i=0;i<count;i++){
    const root=new El("section"),c=config(domain,i),controller=visual.mount(root,c);
    assert.equal(find(root,e=>e.tag==="svg").getAttribute("aria-label"),c.chart.title);
    assert.ok(ofClass(root,"adl-context").textContent.includes(c.chart.denominator));
    assert.ok(find(root,e=>e.tag==="table").textContent.includes(c.views[0].rows[0].id));
    controller.destroy();assert.equal(root.children.length,0);
  }
});
test("selection via focus, keyboard, hover and table updates allowlisted inspector",()=>{
  const root=new El("section"),controller=visual.mount(root,config("mobility",0));
  let event;
  root.addEventListener("adl:selection",e=>{event=e.detail;});
  const m1=mark(root,"m1");
  fire(m1,"focus");
  assert.match(ofClass(root,"adl-inspector").textContent,/Cero explícito/);
  assert.equal(m1.getAttribute("aria-pressed"),"true");
  assert.deepEqual(event,{id:"m1",chartId:"mobility-od",viewId:"all"});
  fire(mark(root,"m2"),"pointerenter",{pointerType:"mouse"});
  assert.equal(event.id,"m2");
  fire(mark(root,"m3"),"keydown",{key:"Enter"});
  assert.equal(event.id,"m3");
  fire(button(root,"m4"),"click");
  assert.match(ofClass(root,"adl-inspector").textContent,/Sin dato/);
  assert.doesNotMatch(root.textContent,/NOT_FOR_BROWSER_OR_EXPORT/);
  assert.equal(controller.select("does-not-exist"),false);
});
test("filter, empty state, reset, shared axes and scoped exports",()=>{
  const root=new El("section"),controller=visual.mount(root,config("commerce",0));
  const select=find(root,e=>e.tag==="select");
  select.value="channel-a";fire(select,"change");
  assert.match(ofClass(root,"adl-context").textContent,/8 transacciones/);
  assert.equal(JSON.parse(controller.getJSON()).context.n,8);
  assert.match(controller.getCSV(),/t1,1,-1/);
  assert.equal(controller.setView("empty"),true);
  assert.match(ofClass(root,"adl-chartbox").textContent,/Sin datos/);
  assert.ok(button(root,"Exportar CSV").disabled);
  assert.ok(button(root,"Exportar JSON").disabled);
  fire(button(root,"Restablecer"),"click");
  assert.equal(controller.getView(),"all");
  assert.match(ofClass(root,"adl-status").textContent,/n = 24/);
});
test("signed bars and missing/zero/neutral cells rendered distinctly",()=>{
  const bar=new El("section"),heat=new El("section");
  visual.mount(bar,config("commerce",1));visual.mount(heat,config("mobility",0));
  assert.ok(ofClass(mark(bar,"b1"),"adl-negative"));
  assert.ok(find(mark(bar,"b2"),e=>e.tag==="circle"));
  assert.match(mark(bar,"b4").textContent,/Sin dato/);
  const fill=id=>find(mark(heat,id),e=>e.tag==="rect").getAttribute("fill");
  assert.notEqual(fill("m1"),fill("m3"));assert.notEqual(fill("m1"),fill("m4"));
});
test("mountSafe fails closed and displays a generic alert",()=>{
  const root=new El("section");
  assert.equal(visual.mountSafe(root,{}).ok,false);
  assert.match(find(root,e=>e.getAttribute("role")==="alert").textContent,/inválida/);
  assert.ok(!walk(root).some(e=>e.tag==="svg"));
});
