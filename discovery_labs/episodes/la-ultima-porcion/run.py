#!/usr/bin/env python3
"""Offline validation of source intake; no training, no primary-source verification."""
import argparse, csv, hashlib, json
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def check():
    manifest=json.loads((ROOT/'data/manifest.json').read_text())
    for document in manifest['documents']:
        data=(ROOT/'data'/document['path']).read_bytes()
        assert len(data)==document['size_bytes'] and hashlib.sha256(data).hexdigest()==document['sha256'], document['id']
    def rows(path, expected, columns):
        with (ROOT/path).open(newline='',encoding='utf8') as f:
            records=list(csv.reader(f))
        assert len(records)-1==expected and all(len(r)==columns for r in records), path
        assert len({r[0] for r in records[1:]})==expected,path
        return records
    source=rows('data/evidencia_cuantitativa.csv',41,25)
    rows('data/fuentes_territoriales.csv',26,19)
    sample=rows('entry_pack/sample_raw.csv',12,25)
    assert all(r in source for r in sample)
    bank=json.loads((ROOT/'entry_pack/questions_master.json').read_text())
    registry=json.loads((ROOT/'research/execution_registry.json').read_text())
    assert len(bank['questions'])==13 and set(registry['executions'])=={q['id'] for q in bank['questions']}
    assert all(q['status']=='PLAN_ONLY' for q in bank['questions'])
    assert registry['approval']=='PENDING'
    print('PASS: 5 source hashes; 41 evidence rows; 26 source records; 12 sample rows; 13 proposed questions; approval pending')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--check',action='store_true',required=True);p.parse_args();check()
