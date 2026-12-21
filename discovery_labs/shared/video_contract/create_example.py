"""Generate original fictitious data and the pinned sample pair; no media download."""
import hashlib
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent / "example"
OUT.mkdir(exist_ok=True)
common = dict(schema_version="1.0.0", episode_id="bikes-synthetic", revision=1, language="es-MX", synthetic=True)
claim = dict(id="bikes:c1", revision=1, text="Solo dos de las tres estaciones ficticias tienen bicicleta.",
             evidence_id="bikes:e1", evidence_revision=1, source="example/stations.csv",
             limitations=["Tres estaciones inventadas, no representan una ciudad."],
             status="verified", allowed_use="editorial")
refs = [{"id": claim["id"], "revision": 1}]

def cue(id_, role, required, purpose, claims=(), alt=None):
    return dict(id=id_, role=role, required=required, purpose=purpose, claims=list(claims), alternative_cue_id=alt)

scenes = [
    dict(id="bikes:s1", narration="¿Encontrarías bicicleta en todas las estaciones?", anchor="¿Encontrarías bicicleta",
         intention="apertura", visual_purpose="Abrir la pregunta.", times={"estimated":[0, 4]},
         claims=[], cues=[cue("bikes:opening","context",False,"Ilustrar la pregunta")]),
    dict(id="bikes:s2", narration="Solo dos de las tres estaciones ficticias tienen bicicleta.",
         anchor="Solo dos de las tres estaciones", intention="cifra", visual_purpose="Mostrar las tres filas.",
         times={"estimated":[4, 10]}, claims=refs,
         cues=[cue("bikes:table","evidence",True,"Datos originales de prueba",refs),
               cue("bikes:chart","chart",True,"Comparar estaciones",refs)],
         chart={"tipo":"barras","tabla":[["Estacion","Bicicleta"],["A",1],["B",0],["C",1]],"titulo":"Estaciones ficticias"},
         editorial={"value":2}),
    dict(id="bikes:s3", narration="Verifica tu estación antes de salir.", anchor="Verifica tu estación",
         intention="cierre", visual_purpose="Cerrar con una acción.", times={"estimated":[10, 14]},
         claims=[], cues=[], editorial={"phrase":"Verifica tu estación"})]
script = dict(**common, kind="script", claims=[claim], scenes=scenes,
              budget=dict(mode="offline", max_api_calls=0,max_attempts=1,currency="MXN",cost_actual=0,cost_limit=0,
                          stop_rule="Detener si falta evidencia o permiso."))
def write(path, data):
    path.write_bytes((json.dumps(data, ensure_ascii=False, indent=2)+"\n").encode("utf-8"))
write(OUT/"script.json", script)
(OUT/"stations.csv").write_bytes(b"Estacion,Bicicleta\nA,1\nB,0\nC,1\n")
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
asset = dict(cue_id="bikes:table",scene_id="bikes:s2",role="evidence",status="ready",path="stations.csv",
             sha256=sha(OUT/"stations.csv"),kind="data",provenance_kind="original",duration_s=None,source_offset_s=0,
             source="example/stations.csv",credit="AI Discovery Labs, datos ficticios creados para prueba",
             license="Original synthetic fixture",permission="own",audio_use="not_applicable",claims=refs)
write(OUT/"media.json",dict(**common,kind="media",script_sha256=sha(OUT/"script.json"),assets=[asset]))
