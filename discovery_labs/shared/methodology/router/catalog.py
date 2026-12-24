"""Inventario de objetos Git. python catalog.py [--snapshots] repo1 repo2 ..."""
import argparse
from collections import defaultdict
from graphlib import CycleError, TopologicalSorter
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import subprocess

HERE = Path(__file__).resolve().parent
METHOD = 'discovery_labs/shared/methodology/'
D = 'DataCollectionMov'
H = 'harness-video'
ROLES = json.loads((HERE / 'catalog_roles.json').read_text('utf8'))
PINNED = json.loads((HERE / 'catalog_remote.json').read_text('utf8'))
GUION = '.claude/skills/guion/'
PACKAGE = 'discovery_labs/packages/guion/skill/'
ORDERS = [f'P{i:02}' for i in range(14)] + ['context']
RELATED_TESTS = {
    'guion': ['guion', 'guion_orden', 'contrato_t13'],
    'primer-corte': ['primer_corte_privado', 'retomas'],
    'marca-senal': ['marca'], 'combinar-efectos': ['intencion'],
    'editar-video': ['integracion'],
}


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                             separators=(',', ':')).encode()).hexdigest()


def topological(graph):
    missing = {d for deps in graph.values() for d in deps if d not in graph}
    if missing:
        raise ValueError(f'Dependencias ausentes: {sorted(missing)}')
    try:
        return list(TopologicalSorter(graph).static_order())
    except CycleError as error:
        raise ValueError('Ciclo: ' + ' -> '.join(error.args[1])) from error


def snapshot(root):
    def git(*args):
        return subprocess.check_output(['git', '-C', str(root), *args])

    if git('rev-parse', '--show-prefix').strip():
        raise ValueError(f'Se necesita la raíz del repositorio: {root}')
    rev = git('rev-parse', '--verify', 'HEAD^{commit}').decode().strip()
    files = {}
    for line in git('ls-tree', '-rz', rev).decode().split('\0'):
        if line:
            meta, path = line.split('\t', 1)
            if meta.split()[1] == 'blob':
                files[path] = meta.split()[2]

    def read(path):
        return git('cat-file', 'blob', files[path])

    return rev, files, read


def routes(files):
    # Execute only the trusted router next to this program. Never execute a scanned clone.
    for path in ['router/index.cjs', 'registry.json']:
        data = (HERE.parent / path).read_bytes().replace(b'\r\n', b'\n')
        blob = subprocess.check_output(['git', 'hash-object', '--stdin'], input=data)
        if files.get(METHOD + path) != blob.decode().strip():
            raise ValueError(f'Router incompatible con la revisión inspeccionada: {path}')
    script = "const {route}=require('./index.cjs'); console.log(JSON.stringify(process.argv.slice(1).map(route)))"
    result = json.loads(subprocess.check_output(['node', '-e', script, *ORDERS[:-1], 'dame contexto'], cwd=HERE))
    graph = {}
    for key, row in zip(ORDERS, result, strict=True):
        if row['key'] != key or row['authorize'] or row['execute']:
            raise ValueError(key)
        for ref in row['read']:
            if posixpath.normpath(METHOD + ref) not in files:
                raise ValueError(f'{key}: falta {ref}')
        graph[key] = row['dependencies']
    # Validate declared module edges separately, including P07 before phase specialization.
    registry = json.loads((HERE.parent / 'registry.json').read_text('utf8'))
    declared = {key: [] for key in ORDERS}
    for folder, ids, trigger, deps in registry['modules']:
        for key in ids.split():
            if key not in declared or METHOD + folder + '/SKILL.md' not in files:
                raise ValueError(f'Módulo inválido: {key} {folder}')
            declared[key] = deps
    topological(declared)
    # The router describes alternatives in prose. Keep its raw condition in the report.
    orders = {}
    for mode, dependencies in [('early', ['P01']), ('final', ['P05', 'P06'])]:
        edges = {**graph, 'P07': dependencies}
        orders[mode] = dict(edges=edges, order=topological(edges))
    return dict(steps=result, declared=declared, scenarios=orders)


def activation(repo, path, files, read, router):
    evidence = []
    if repo == D:
        for step in router['steps']:
            if any(posixpath.normpath(METHOD + p) == path for p in step['read']):
                evidence.append('route:' + step['key'])
            elif path.endswith('primer-espectador/SKILL.md') and any(posixpath.dirname(posixpath.normpath(METHOD + p)) == posixpath.dirname(path)
                     for p in step['read']):
                evidence.append('support:' + step['key'])
    if read:
        for ref in sorted(files):
            if ref == path:
                continue
            if (PurePosixPath(ref).name not in ('AGENTS.md', 'CLAUDE.md')
                    and ref not in (METHOD + 'README.md',
                                    'discovery_labs/shared/skills/primer-espectador/SKILL.md',
                                    'discovery_labs/shared/skills/scientific-visual-storytelling/SKILL.md')):
                continue
            folder = posixpath.dirname(path)
            relative = posixpath.relpath(folder, posixpath.dirname(ref))
            doc = read(ref).decode('utf-8-sig')
            if relative + '/SKILL.md' in doc or folder + '/SKILL.md' in doc or (
                    folder.startswith(('.', 'corporate-', 'capsulas/')) and folder in doc):
                evidence.append('reference:' + ref)
            elif path.startswith('.agents/skills/') and '.agents/skills' in doc and ref == 'AGENTS.md':
                evidence.append('directory:' + ref)
    elif repo == H:
        evidence.append('directory:AGENTS.md')
    return evidence


def origin(bundle, read):
    pin = PINNED[H]['guion_pin']
    declaration = read(GUION + 'ORIGEN.md').decode('utf-8-sig')
    if 'jcval94/harness-video' not in declaration or 'commit ' + pin['revision'] not in declaration:
        raise ValueError('Revisar procedencia de guion y actualizar el pin verificado')
    expected = {p[len(GUION):]: b for p, b in PINNED[H]['files'].items() if p.startswith(GUION)}
    if {p: b for p, b in bundle.items() if p != 'ORIGEN.md'} != expected:
        raise ValueError('Divergencia del paquete guion respecto a la fuente fijada')
    hashes = dict(re.findall(r'\| `([^`]+)` \| `([a-f0-9]{64})`', declaration))
    if hashes != {p: sha256(read(GUION + p)).hexdigest() for p in expected}:
        raise ValueError('Manifiesto ORIGEN.md incompleto o alterado')
    return dict(repo=H, **pin, verified_files=len(expected))


def local_guion(bundle, files, read, revision):
    source = {p[len(PACKAGE):]: b for p, b in files.items() if p.startswith(PACKAGE)}
    if source != {p: b for p, b in bundle.items() if p != 'ORIGEN.md'}:
        raise ValueError('Divergencia entre paquete y adaptador de guion')
    declaration = read(GUION + 'ORIGEN.md').decode('utf8')
    if 'jcval94/DataCollectionMov' not in declaration or PACKAGE not in declaration:
        raise ValueError('Falta la procedencia local de guion')
    hashes = dict(re.findall(r'\| `([^`]+)` \| `([a-f0-9]{64})`', declaration))
    if hashes != {p: sha256(read(PACKAGE + p)).hexdigest() for p in source}:
        raise ValueError('Manifiesto local de guion incompleto o alterado')
    return dict(repo=D, revision=revision, path=PACKAGE, verified_files=len(source))


def inventory(roots, snapshots=False):
    sources = {}
    for root in map(lambda p: Path(p).resolve(), roots):
        entry = snapshot(root)
        name = D if METHOD + 'router/SKILL.md' in entry[1] else root.name
        if name in sources:
            raise ValueError(name)
        sources[name] = entry
    if snapshots:
        for repo, entry in PINNED.items():
            sources.setdefault(repo, (entry['revision'], entry['files'], None))
    skills, revisions, router = [], {}, {}
    for repo, (rev, files, read) in sorted(sources.items()):
        revisions[repo] = rev
        if METHOD + 'router/SKILL.md' in files:
            router = routes(files)
        elif repo == D:
            raise ValueError('Falta el router de DataCollectionMov')
        cache = {}
        def cached(path):
            if path not in cache:
                cache[path] = read(path)
            return cache[path]
        for path in sorted(files):
            if PurePosixPath(path).name != 'SKILL.md':
                continue
            folder = path[:-len('SKILL.md')]
            package = repo == D and folder == PACKAGE
            slug = 'guion' if package else PurePosixPath(folder).name
            bundle = {p[len(folder):]: b for p, b in files.items() if p.startswith(folder)}
            doc = cached(path).decode('utf-8-sig') if read else ''
            header = doc.split('---', 2)[1] if doc.startswith('---') else ''
            version = re.search(r'(?m)^version:\s*(\S+)', header)
            historical = path.startswith('discovery_labs/episodes/')
            role, inputs, outputs = ROLES.get(slug, (None, None, None))
            refs = activation(repo, path, files, cached if read else None, router)
            tests = [p for p in bundle if re.search(r'(^|/)test(_.*)?\.(py|cjs)$', p)]
            tests = [folder + p for p in tests]
            if repo == H:
                tests += [f'tests/test_{t}.py' for t in RELATED_TESTS.get(slug, [])]
                if not set(tests) <= files.keys():
                    raise ValueError(f'Revisar pruebas de {slug}')
            source = dict(repo=repo, revision=rev)
            if folder == GUION and repo != H:
                if repo == D and PACKAGE + 'SKILL.md' in files:
                    source = local_guion(bundle, files, cached, rev)
                    tests += sorted(p for p in files if p.startswith('discovery_labs/tests/test_guion'))
                else:
                    source = origin(bundle, cached)
            gaps = [k for k, v in dict(function=role, activation=refs, tests=tests,
                                       semantic_version=version).items() if not v]
            examples = [folder + p for p in bundle if re.search(r'(^|/)(examples?|ejemplos?)[./]', p)]
            skills.append(dict(id=repo + '/' + path, blob=files[path], files=len(bundle),
                               bundle_sha256=digest(bundle), version=version[1].strip('"') if version else None,
                               function=role, inputs=inputs, outputs=outputs, owner_repo=source['repo'],
                               source=source, consumers=[repo], activation=refs, tests=sorted(tests),
                               examples=sorted(examples), cost=None, gaps=gaps, dependencies=[],
                               scope='historical' if historical else 'package' if package else repo, authorize=False))
    # Explicit prerequisites for a data episode. Router order IDs remain a separate graph.
    by_name = {s['id'].split('/')[-2]: s['id'] for s in skills
               if s['scope'] == D and s['id'].startswith((D + '/discovery_labs/shared/', D + '/.claude/'))}
    requires = {'primer-espectador': ['lenguaje-de-los-datos'],
                'partes': ['capitulos'], 'story': ['capitulos'], 'guion': ['capitulos'],
                'video-retention-review': ['guion'], 'fresh-eyes-audience': ['guion']}
    for skill in skills:
        if skill['scope'] == D:
            name = skill['id'].split('/')[-2]
            skill['dependencies'] = [by_name[n] for n in requires.get(name, [])]
        if skill['id'] == H + '/' + GUION + 'SKILL.md':
            skill['consumers'] = sorted(s['id'].split('/')[0] for s in skills
                                        if s['id'].endswith('/' + GUION + 'SKILL.md')
                                        and s['source']['repo'] == H)
    graph = {s['id']: s['dependencies'] for s in skills if s['scope'] == D}

    def groups(key):
        index = defaultdict(list)
        for skill in skills:
            if skill[key]:
                index[skill[key]].append(skill['id'])
        return {k: v for k, v in sorted(index.items()) if len(v) > 1}

    return dict(revisions=revisions, skills=skills, router=router,
                roles_sha256=digest(ROLES),
                snapshot_only=sorted(k for k, v in sources.items() if not v[2]),
                identical_folders=list(groups('bundle_sha256').values()),
                identical_skills=groups('blob'), functional_overlap=groups('function'),
                episode_order=topological(graph))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('roots', nargs='+')
    parser.add_argument('--snapshots', action='store_true', help='Incluir cortes Git de los repos ausentes')
    args = parser.parse_args()
    print(json.dumps(inventory(args.roots, args.snapshots), indent=2, ensure_ascii=False))
