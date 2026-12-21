"""Generate the JSON Schema. Run only when revising the contract."""
import json
from pathlib import Path

def obj(fields, optional=()):
    return {"type":"object","additionalProperties":False,"required":[k for k in fields if k not in optional],"properties":fields}

def arr(item, min_items=0):
    return {"type":"array","items":item,"minItems":min_items}

def enum(*values):
    return {"enum":list(values)}

s={"type":"string","minLength":1}
ident={"type":"string","pattern":"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,127}$"}
sha={"type":"string","pattern":"^[a-f0-9]{64}$"}
num={"type":"number"}
pos={"type":"number","minimum":0}
integer={"type":"integer","minimum":1}
boolean={"type":"boolean"}
nullable_num={"type":["number","null"],"minimum":0}
nullable_str={"type":["string","null"],"minLength":1}
interval={"type":"array","items":pos,"minItems":2,"maxItems":2}
times=obj({"estimated":interval,"first_cut":interval,"montage":interval},("first_cut","montage"))
claim=obj({"id":ident,"revision":integer,"text":s,"evidence_id":ident,"evidence_revision":integer,"source":s,
           "limitations":arr(s),"status":enum("draft","verified","blocked"),"allowed_use":enum("internal","editorial","none")})
ref=obj({"id":ident,"revision":integer})
cue=obj({"id":ident,"role":enum("context","evidence","chart","decoration"),"required":boolean,
         "purpose":s,"claims":arr(ref),"alternative_cue_id":{"type":["string","null"]},
         "offset_s":pos,"duration_s":pos},("offset_s","duration_s"))
chart=obj({"tipo":enum("barras","histograma","linea","area","caja","dispersion","clustering","ridgeline","dona","cascada","mapa_calor","carrera"),
           "tabla":arr(arr({"type":["string","number"]},1),2),"titulo":s},("titulo",))
scene=obj({"id":ident,"narration":s,"anchor":s,"intention":enum("apertura","seccion","cifra","explicacion","definicion","revelacion","cita","profundidad","cierre"),
           "visual_purpose":s,"times":times,"claims":arr(ref),"cues":arr(cue),"chart":chart,
           "editorial":obj({"title":s,"promise":s,"value":num,"prefix":s,"suffix":s,"term":s,"definition":s,"quote":s,"author":s,"phrase":s,"hook_anchor":s},("title","promise","value","prefix","suffix","term","definition","quote","author","phrase","hook_anchor"))},("chart","editorial"))
budget=obj({"mode":enum("offline","capped"),"max_api_calls":{"type":"integer","minimum":0},"max_attempts":integer,
            "currency":enum("MXN","USD"),"cost_actual":nullable_num,"cost_limit":pos,"stop_rule":s})
common={"schema_version":enum("1.0.0"),"episode_id":ident,"revision":integer,"language":{"type":"string","pattern":"^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$"},"synthetic":boolean}
script=obj({**common,"kind":enum("script"),"claims":arr(claim),"scenes":arr(scene,1),"budget":budget})
# Each binding is the result of inspecting a local file or declaring that the cue is unresolved.
asset=obj({"cue_id":ident,"scene_id":ident,"role":enum("context","evidence","chart","decoration"),
           "status":enum("ready","review","missing"),"path":nullable_str,"sha256":{"type":["string","null"],"pattern":"^[a-f0-9]{64}$"},
           "kind":enum("image","video","audio","data","unknown"),"provenance_kind":enum("documentary","original","stock","unknown"),"duration_s":nullable_num,"source_offset_s":pos,
           "source":nullable_str,"credit":nullable_str,"license":nullable_str,
           "permission":enum("authorized","own","public_domain","licensed","uncertain","denied"),
           "audio_use":enum("mute","authorized","not_applicable"),"claims":arr(ref)})
media=obj({**common,"kind":enum("media"),"script_sha256":sha,"assets":arr(asset)})
# Use $defs for standard validators; the offline validator supports this disjoint subset.
schema={"$schema":"https://json-schema.org/draft/2020-12/schema","title":"ADL video exchange v1.0.0",
        "oneOf":[script,media]}
Path(__file__).with_name("schema.json").write_text(json.dumps(schema,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
