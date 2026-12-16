const assert=require("node:assert/strict"),test=require("node:test"),fs=require("node:fs"),path=require("node:path");
const root=path.resolve(__dirname,"..");
const visual=require("../../../../../../shared/visualization/adl-visual.js");
const html=fs.readFileSync(path.join(root,"index.html"),"utf8");
const cfg=JSON.parse(html.match(/<script type="application\/json" id="adl-report-charts">([\s\S]*?)<\/script>/)[1]);
test("real frozen O1 charts normalize; fixed scale across all k",()=>{
  const s=visual.normalize(cfg[0]), g=visual.normalize(cfg[1]);
  assert.deepEqual(visual.sharedDomain(s,["value"],true),[-1,1]);
  assert.deepEqual(visual.sharedDomain(g,["value"],true),[0,381]);
  assert.deepEqual(g.views.map(x=>x.rows.length),[2,3,4,5,6]);
});
test("CSV and JSON export reflect exactly one k, no held O2",()=>{
  const g=visual.normalize(cfg[1]);
  for(const v of g.views){
    const exported=JSON.parse(visual.exportView(g,v)); const csv=visual.toCSV(v.rows,g.fields);
    assert.equal(exported.context.n,381);assert.equal(exported.view_id,v.id);
    assert.equal(exported.rows.reduce((n,r)=>n+r.value,0),381);
    assert.equal(csv.trim().split("\r\n").length,v.rows.length+1);
    assert.equal(exported.chart.rights_status,"DATA_ONLY");
    assert.doesNotMatch(JSON.stringify(exported),/leave_one_season_out|complete_case_grid|aligned_changes/);
  }
});
