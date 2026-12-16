'use strict'
const assert=require('node:assert/strict')
const count=x=>Number.isSafeInteger(x)&&x>=0
const tag=x=>typeof x==='string'&&x.trim().length>0
function learn(beats,log) {
  assert(log.version==='0.1.0' && log.synthetic===true && beats.length)
  const {cut,window,source,traffic,episode,context,counts,segments}=log
  assert([window,source,episode,traffic].every(tag)&&/^[a-f0-9]{64}$/.test(cut))
  assert(['opening','ending','archetype','edit','algorithms','visual'].every(k=>tag(context[k])))
  for(const k of ['impressions','clicks','views','comments','subscribers','watch_s','rework','production_s'])
    assert(count(counts[k])||counts[k]===null,k)
  assert(counts.cost===null||(Number.isFinite(counts.cost)&&counts.cost>=0))
  assert(counts.clicks===null||(count(counts.impressions)&&counts.clicks<=counts.impressions))
  const ratio=(n,d)=>n===null||!d?null:n/d
  const ids=new Map()
  const scope=require('node:crypto').createHash('sha256').update(JSON.stringify([cut,window,traffic,source])).digest('hex').slice(0,24)
  let end=0
  for(const b of beats){
    assert(b.synthetic===true && Number.isSafeInteger(b.revision) && b.revision>0 && Number.isFinite(b.payload.end_s) && b.status==='draft' && b.episode_id===episode && b.artifact_type==='beat')
    assert(!ids.has(b.artifact_id)&&b.payload.start_s===end&&b.payload.end_s>end)
    ids.set(b.artifact_id,b);end=b.payload.end_s
  }
  const seen=new Set(),metrics=[]
  for(const s of segments){
    const b=ids.get(s.id)
    assert(b && !seen.has(s.id)&&s.cut===cut&&s.revision===b.revision)
    seen.add(s.id)
    assert(count(s.starts)&&s.starts>0&&count(s.present)&&s.present<=s.starts&&count(s.replays))
    for(const [metric,value] of [['present_share',s.present/s.starts],['repeat_events_per_start',s.replays/s.starts]]){
      metrics.push({episode_id:episode,artifact_type:'metric',artifact_id:s.id+'-'+scope+'-'+(metric==='present_share'?'share':'repeat'),
        synthetic:true,revision:1,ref_revisions:{[s.id]:s.revision},owner:'P12',status:'draft',schema_version:'1.0.0',
        payload:{beat_id:s.id,metric,value,denominator:s.starts,observed:false,window,source,traffic,cut,unit:'ratio'}})
    }
  }
  const mean_s=ratio(counts.watch_s,counts.views)
  return {metrics,missing:[...ids.keys()].filter(k=>!seen.has(k)),cut,window,traffic,source,episode,context,counts,
    ctr:ratio(counts.clicks,counts.impressions),mean_s,mean_fraction:ratio(mean_s,end),duration:end,
    inference:'synthetic only',promotion:false}
}
function demo(beats=require('../story/index.cjs').demo().beats){
  const cut='c73408b37a4735f95bd3dee53b0a8039be57884c294e2c5feae605f917a288b1'
  const log={cut,version:'0.1.0',synthetic:true,episode:'bikes',window:'synthetic-day-1',traffic:'simulated',source:'fixture',
    context:{opening:'pregunta',ending:'verifica la hora',edit:'8 s por escena',archetype:'misterio',algorithms:'conteo pareado',visual:'pares'},
    counts:{impressions:200,clicks:10,views:10,watch_s:400,comments:null,subscribers:null,cost:null,production_s:null,rework:null},
    segments:beats.slice(0,6).map((b,i)=>({cut,id:b.artifact_id,revision:b.revision,starts:10,present:10-i,replays:i===4?12:0}))}
  return {log,...learn(beats,log)}
}
module.exports={learn,demo}
if(require.main===module)console.log(JSON.stringify(demo(),null,2))
