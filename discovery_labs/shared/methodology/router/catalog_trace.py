"""Instrumentación optativa del coordinador. Solo recibe adaptadores de confianza."""
from datetime import datetime, timezone
import json
from pathlib import Path
from catalog import HERE, digest, topological

PILOT = json.loads((HERE / "catalog_ross.json").read_text("utf8"))

KINDS = {'jc_original', 'attributed_unverified', 'reconstruction', 'external',
         'generated_script', 'channel', 'human_rating', 'experiment'}


def now():
    return datetime.now(timezone.utc).isoformat()


def validate_refs(refs):
    seen = set()
    for ref in refs:
        if set(ref) != {'id', 'kind', 'source'} or not all(isinstance(x, str) and x.strip()
                                                         for x in ref.values()):
            raise ValueError('Referencia incompleta')
        kind, key = ref['kind'], ref['id']
        if kind not in KINDS or key in seen or kind in {'human_rating', 'experiment'}:
            raise ValueError('Separar evaluación y generación')
        if any(key in ids and kind != category for category, ids in PILOT['references'].items()):
            raise ValueError('Procedencia incompatible')
        if key in PILOT['human_ratings']['scores'] and kind != 'generated_script':
            raise ValueError('Guion generado')
        if kind == 'jc_original' and (key not in PILOT['references']['jc_original']
                                      or ref['source'] != PILOT['index']):
            raise ValueError('Falta verificar el original en el índice de JC')
        seen.add(key)


def run(catalog, plan, adapters, payload, path, *, run_id, refs, controls, synthetic=True):
    """One attempt per exclusive file. Each adapter returns a JSON-compatible artifact.

    A missing adapter means skipped. Evidence hashes identify outputs without storing text.
    The caller is responsible for persisting authorized artifacts and the trace.
    """
    validate_refs(refs)
    if not run_id or not {'model', 'config', 'budget', 'prompt_id'} <= controls.keys():
        raise ValueError('Faltan identificador o controles')
    skills = {s['id']: s for s in catalog['skills']}
    if len(set(plan)) != len(plan) or not set(plan) <= set(catalog['episode_order']):
        raise ValueError('Plan repetido, histórico o externo')
    graph = {key: skills[key]['dependencies'] for key in plan}
    topological(graph)
    if any(plan.index(dep) >= plan.index(key) for key in plan for dep in graph[key]):
        raise ValueError('Orden incompatible con las dependencias')
    record = dict(schema='adl-trace/1', run_id=run_id, episode='bob-ross', synthetic=synthetic,
                  authorize=False, planned=plan, applied=[], events=[], refs=refs,
                  controls=controls, input_sha256=digest(payload), catalog_sha256=digest(catalog),
                  revisions=catalog['revisions'], started=now(), status='running', cost=None)
    # Flush before invoking each adapter so interrupted attempts remain distinguishable.
    with Path(path).open('x', encoding='utf8') as stream:
        def save():
            stream.seek(0)
            json.dump(record, stream, ensure_ascii=False, indent=2)
            stream.truncate()
            stream.flush()

        save()
        for key in plan:
            skill = skills[key]
            event = dict(skill_id=key, version=skill['version'], bundle=skill['bundle_sha256'],
                         input_sha256=digest(payload), started=now(), status='running')
            record['events'].append(event)
            save()
            try:
                if not set(graph[key]) <= set(record['applied']):
                    event['status'] = 'blocked'
                elif key not in adapters:
                    event['status'] = 'skipped'
                else:
                    output = adapters[key](payload)
                    if output is None:
                        raise ValueError('Falta artefacto')
                    event.update(status='applied', output_sha256=digest(output))
                    record['applied'].append(key)
                    payload = output
            except Exception as exc:
                event.update(status='failed', error=type(exc).__name__)
                record.update(status='failed', ended=now())
                raise
            finally:
                event['ended'] = now()
                save()
        record.update(status='complete' if record['applied'] == plan else 'partial',
                      output_sha256=digest(payload), ended=now())
        save()
    return record
