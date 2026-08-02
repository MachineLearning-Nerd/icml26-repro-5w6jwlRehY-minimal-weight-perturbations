import json
from pathlib import Path

def test_contract_shape():
    p=Path(__file__).parents[1]
    claims=json.loads((p/'contract/live_claims.json').read_text())
    man=json.loads((p/'contract/contract_manifest.json').read_text())
    assert man['openreview_id']=='5w6jwlRehY'
    assert len(claims)==6
    assert man['max_points']==12

def test_source_manifest_present():
    p=Path(__file__).parents[1]/'evidence/source'
    assert (p/'arxiv_source.tar.gz').exists() and (p/'paper.pdf').exists()
    assert (p/'SHA256SUMS').read_text().count('\n')==2
