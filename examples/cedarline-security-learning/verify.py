"""Check the exact standalone Cedarline portfolio bundle with the standard library."""
from pathlib import Path
from html.parser import HTMLParser
import hashlib,json,re
R=Path(__file__).resolve().parent
q=json.loads((R/'QA.json').read_text(encoding='utf-8'))
for name,digest in q['rendered_asset_sha256'].items():
    assert hashlib.sha256((R/name).read_bytes()).hexdigest()==digest,name
class Scan(HTMLParser):
    def __init__(self):super().__init__();self.links=[];self.csp=''
    def handle_starttag(self,t,attrs):
        d=dict(attrs)
        self.links.extend((t,k,v) for k,v in attrs if k in ['src','href','action','poster','srcset'])
        if t=='meta' and d.get('http-equiv','').lower()=='content-security-policy':self.csp=d['content']
for n in ['index.html','enterprise-trends.html','personal-progress.html']:
    s=(R/n).read_text(encoding='utf-8');h=Scan();h.feed(s)
    expected=[('a','href','enterprise-trends.html'),('a','href','personal-progress.html')] if n=='index.html' else []
    assert h.links==expected,n
    assert "default-src 'none'" in h.csp and (n=='index.html' or "connect-src 'none'" in h.csp)
    assert not re.search(r'\b(?:fetch\s*\(|XMLHttpRequest\b|WebSocket\b|EventSource\b|sendBeacon\b|serviceWorker\b|localStorage\b|sessionStorage\b|indexedDB\b)',s)
def payload(n):return json.loads(re.search(r'<script id="snapshot" type="application/json">(.*?)</script>',(R/n).read_text(encoding='utf-8'),re.S)[1])
e=payload('enterprise-trends.html');p=payload('personal-progress.html')
assert all(x['company']=='Cedarline Field Services (fictional)' and x['creator']=='DataMind' for x in [e,p])
assert set(p)=={'company','creator','asOf','label','learner','learnerDescription','learning'}
assert p['learner']=='Rowan' and len(p['learning'])==12
fields={'month','period','title','assigned','due','completed','status','required','done','overdue','unknown','next'}
assert all(set(row)==fields for row in p['learning'])
assert len({row['period'] for row in p['learning']})==12
assert [sum(row[k] for row in p['learning']) for k in ['required','done','overdue']]==[12,10,1]
assert len(e['companyPeriods'])==12 and len(e['cohortPeriods'])==72
closed=[row for row in e['companyPeriods'] if row['state']=='Closed']
assert len(closed)==11 and [sum(row[k] for row in closed) for k in ['finalized','interaction','reported']]==[2412,351,1425]
opened=[row for row in e['companyPeriods'] if row['state']=='Open']
assert len(opened)==1 and all(opened[0][k] is None for k in ['finalized','interaction','reported'])
released=[row for row in e['cohortPeriods'] if row['release']=='Released']
withheld=[row for row in e['cohortPeriods'] if row['release']!='Released']
assert len(released)==66 and all(row['finalized']>=20 for row in released)
assert len(withheld)==6 and all(all(row[k] is None for k in ['eligible','assigned','delivered','matured','finalized','interaction','reported','overdue','missing','owner','outreach','due','next']) for row in withheld)
assert len(q['browser_checks'])==46 and all(c['passed'] for c in q['browser_checks'])
assert q['network_requests_attempted']==0 and q['browser_errors']==0
print('PASS: rendered hashes, offline resources, synthetic totals, suppressed cohorts, and one-learner payload')
