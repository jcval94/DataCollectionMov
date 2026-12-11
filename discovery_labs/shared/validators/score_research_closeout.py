#!/usr/bin/env python3
"""Validate the documentary contract and score one episode; never approve it."""
import argparse
import json
import re
from datetime import date
from pathlib import Path

SHA = re.compile(r'^[0-9a-f]{40}$')
REASONS = {'material_error', 'reproducibility', 'provenance', 'rights_privacy', 'new_material_evidence'}

def require(record, fields, label):
    if not isinstance(record, dict):
        raise ValueError(f'{label}: expected an object')
    for key in fields:
        value = record.get(key)
        if not (isinstance(value, str) and value.strip()):
            raise ValueError(f'{label}: missing {key}')

def parse_date(value):
    if not isinstance(value, str) or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', value):
        raise ValueError('expected date YYYY-MM-DD')
    return date.fromisoformat(value)

def score(data):
    if not isinstance(data, dict) or data.get('schema_version') != 1 or not isinstance(data.get('events'), list):
        raise ValueError('schema_version 1 and events array required')
    events, close = data['events'], data.get('closeout')
    if close is None and not events:
        return {'status': 'not_closed', 'reopenings': 0, 'bonus': 0, 'points': 0}
    require(data, ('episode_id',), 'ledger')
    require(close, ('date', 'commit', 'approval_ref', 'evidence_ref'), 'closeout')
    if not SHA.fullmatch(close['commit']):
        raise ValueError('closeout: use full approved commit SHA')
    previous_date = parse_date(close['date'])
    ids, causes = set(), set()
    final = False
    for event in events:
        require(event, ('id', 'date', 'type'), 'event')
        name = event['id']
        if name in ids:
            raise ValueError(f'{name}: duplicate event id')
        ids.add(name)
        event_date = parse_date(event['date'])
        if event_date < previous_date:
            raise ValueError(f'{name}: date precedes closeout or previous event')
        previous_date = event_date
        if event['type'] == 'reopened':
            require(event, ('reason_code','root_cause','why_return','claim_ref','evidence_ref',
                            'why_edit_insufficient','decision_changed','scope','stop_condition',
                            'review_ref','hold_status'), name)
            if event['reason_code'] not in REASONS:
                raise ValueError(f'{name}: reason is not scientific/material')
            cause = event['root_cause'].strip().casefold()
            if cause in causes:
                raise ValueError(f'{name}: duplicate root cause; amend the existing event by reference')
            causes.add(cause)
        elif event['type'] == 'final_video_delivered':
            require(event, ('story_commit','story_approval_ref','delivery_ref'), name)
            if not SHA.fullmatch(event['story_commit']) or final:
                raise ValueError(f'{name}: final video requires a valid version and is logged once')
            final = True
        elif event['type'] == 'amendment':
            require(event, ('target_event_id', 'correction', 'review_ref'), name)
            if event['target_event_id'] == name or event['target_event_id'] not in ids:
                raise ValueError(f'{name}: amendment must reference an earlier event')
        else:
            raise ValueError(f'{name}: unsupported event type')
    reopenings = len(causes)
    bonus = 5 if final and reopenings == 0 else 0
    return {'status':'closed', 'reopenings':reopenings, 'bonus':bonus, 'points':bonus - 2*reopenings}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ledger', type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(score(json.loads(args.ledger.read_text(encoding='utf-8'))), ensure_ascii=False))
    except (ValueError, OSError) as exc:
        parser.exit(2, f'{exc}\n')

if __name__ == '__main__':
    main()
