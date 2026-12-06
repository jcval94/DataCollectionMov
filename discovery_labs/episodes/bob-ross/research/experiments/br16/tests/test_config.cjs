const test=require("node:test"),assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path");
const core=require("../../../../../../shared/visualization/adl-visual.js");
const dir=path.resolve(__dirname,"..");
const html=fs.readFileSync(path.join(dir,"index.html"),"utf8");
const configs=JSON.parse(html.match(/<script type="application\/json" id="adl-report-charts">([\s\S]*?)<\/script>/)[1]);
const results=JSON.parse(require("node:zlib").gunzipSync(fs.readFileSync(path.join(dir,"results.json.gz"))).toString("utf8"));
test("all charts use canonical validated renderer and exact evidence",()=>{
 assert.equal(configs.length,3);
 for(const c of configs){
   const n=core.normalize(c);
   assert.equal(n.views.length,c.chart.chart_id==="BR16-MODEL"?2:4);
   for(const v of n.views){
     const d=results.populations[v.id], exported=JSON.parse(core.exportView(n,v));
     assert.equal(exported.context.n,d.description.n);
     if(c.chart.chart_id==="BR16-SUPPORT"){
       for(const r of v.rows){assert.equal(r.support,d.description.profiles[r.id].support);assert.equal(r.oof,d.oof.summary[r.id].support)}
     }else if(c.chart.chart_id==="BR16-NULL"){
       assert.equal(v.rows.reduce((a,r)=>a+r.count,0),10000);
       assert.equal(v.rows.find(r=>r.label.includes("*")).stat,d.permutation.marginal.observed);
     }else{
       assert.deepEqual(v.rows.map(r=>r.loss),d.model.mean_losses);
     }
   }
 }
});
test("all views share zero-inclusive scales; no clipping",()=>{
 for(const c of configs){
   const n=core.normalize(c), domain=core.sharedDomain(n,[n.spec.value],true,true);
   assert.ok(domain[0]<=0&&domain[1]>=0);
   for(const v of n.views)for(const r of v.rows)assert.ok(r[n.spec.value]<=domain[1]);
 }
});
