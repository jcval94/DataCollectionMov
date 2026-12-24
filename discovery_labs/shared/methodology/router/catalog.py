"""python catalog.py repo1 repo2 ... > catalog.json. Solo objetos Git, sin red."""
from collections import defaultdict
import json
from pathlib import Path
import subprocess
import sys

def inventory(roots):
    repos, skills, groups = {}, [], defaultdict(list)
    for root in sorted(map(Path, roots), key=lambda p: p.name):
        name = root.name
        if name in repos:
            raise ValueError(name)
        def git(*args):
            return subprocess.check_output(['git','-C',str(root),*args],text=True)
        rev = repos[name] = git('rev-parse','HEAD').strip()
        files = {}
        for line in git('ls-tree','-rz',rev).split('\0'):
            if line:
                meta, path = line.split('\t',1)
                if meta.split()[1] == 'blob':
                    files[path] = meta.split()[2]
        for path in sorted(files):
            if Path(path).name != 'SKILL.md':
                continue
            sid = name + '/' + path
            folder = path[:-8]
            bundle = tuple(sorted((p[len(folder):],v) for p,v in files.items() if p.startswith(folder)))
            skills.append(dict(id=sid, blob=files[path], files=len(bundle)))
            groups[bundle].append(sid)
    return dict(revisions=repos, skills=skills, identical_folders=[v for v in groups.values() if len(v)>1])

if __name__ == '__main__':
    if len(sys.argv)<2:
        sys.exit(__doc__)
    print(json.dumps(inventory(sys.argv[1:]),indent=2,ensure_ascii=False))
