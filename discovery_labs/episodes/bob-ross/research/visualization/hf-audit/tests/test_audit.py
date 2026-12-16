"""Invariants of this commit-pinned audit, not approval or browser certification."""
from pathlib import Path
from html.parser import HTMLParser
import hashlib
import json
import struct
import sys
import unittest
from urllib.parse import unquote

A = Path(__file__).resolve().parents[1]
E = A.parents[2]
sys.path.insert(0,str(A))
import verify_evidence

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

class AuditHTML(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links=[]; self.ids=set(); self.missing_alt=[]
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if 'id' in a: self.ids.add(a['id'])
        for key in ('src','href'):
            if key in a: self.links.append(a[key])
        if tag=='img' and not a.get('alt'): self.missing_alt.append(a.get('src'))

class AuditTests(unittest.TestCase):
    def test_independent_evidence_matches_saved_audit(self):
        self.assertEqual(verify_evidence.run(),json.loads((A/'evidence/numerical_checks.json').read_text()))

    def test_source_bytes_and_captures(self):
        m=json.loads((A/'manifest.json').read_text())
        self.assertEqual(m['status'],'DRAFT')
        self.assertFalse(m['new_experiments'])
        self.assertEqual(m['charts'],[])
        self.assertEqual(len(m['source_report_sha256']),4)
        for path,h in m['source_report_sha256'].items():
            self.assertEqual(sha(E/path),h,path)
        self.assertEqual(len(m['figure_reviews']),8)
        self.assertEqual(len(set(x['sha256'] for x in m['figure_reviews'])),6)
        for f in m['figure_reviews']:
            self.assertEqual(sha(E/f['source_path']),f['sha256'])
            self.assertFalse(f['mobile_checked'] or f['desktop_checked'])
            for file,width in zip(f['captures'],(920,300)):
                b=(A/file).read_bytes()
                self.assertEqual(b[:8],b'\x89PNG\r\n\x1a\n',file)
                w,h=struct.unpack('>II',b[16:24])
                self.assertEqual(w,width,file)
                self.assertGreater(h,0)

    def test_status_not_promoted(self):
        m=json.loads((A/'manifest.json').read_text())
        q=json.loads((A/'evidence/qa_log.json').read_text())
        for item in ('desktop_html_checked','mobile_html_checked','keyboard_checked','tap_checked',
                     'screen_reader_checked','console_checked','offline_browser_checked','export_checked',
                     'approval_changed','published'):
            self.assertFalse(q[item],item)
        self.assertEqual(m['scientific_gate'],'PENDING')
        self.assertEqual(m['hf02_gate'],'PENDING')
        self.assertEqual(m['audiovisual'],'BLOCKED')

    def test_review_html_local_links_and_image_alt(self):
        p=AuditHTML()
        p.feed((A/'index.html').read_text())
        self.assertFalse(p.missing_alt)
        for href in p.links:
            href=unquote(href)
            if href.startswith('#'):
                self.assertIn(href[1:],p.ids,href)
            elif '://' not in href and not href.startswith('mailto:'):
                self.assertTrue((A/href.split('#')[0]).exists(),href)

if __name__=='__main__':
    unittest.main()
