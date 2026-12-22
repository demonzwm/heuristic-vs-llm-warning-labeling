"""Validate the frozen EvoGuidance release without an API call."""
import hashlib
import json
from collections import Counter
from pathlib import Path

root=Path(__file__).resolve().parents[2]
folder=root/'05_evoguidance'
read=lambda p:json.loads(p.read_text(encoding='utf-8'))
sha=lambda p:hashlib.sha256(p.read_bytes().replace(b'\r\n',b'\n')).hexdigest()
requests=read(folder/'deepseek_v4_flash/requests_1027.json')
responses=read(folder/'deepseek_v4_flash/responses_1027.json')
predictions=read(folder/'deepseek_v4_flash/predictions_1027.json')
facts=read(folder/'data/cross_version_matching_1027.json')
gt=read(root/'04_analysis/ground_truth/ground_truth_labels_1027.json')
assert all(len(rows)==len({int(r['warning_id']) for r in rows})==1027 for rows in (requests,responses,predictions,facts,gt))
ids={r['warning_id'] for r in requests}
assert all({r['warning_id'] for r in rows}==ids for rows in (responses,predictions,facts,gt))
by_response={r['warning_id']:r for r in responses};by_prediction={r['warning_id']:r for r in predictions}
by_fact={r['warning_id']:r['cross_version_matching'] for r in facts}
for r in requests:
 i=r['warning_id'];o=by_response[i];p=by_prediction[i]
 assert o['status']=='success' and o['request_sha256']==r['request_sha256']==p['request_sha256']
 assert o['parsed_output']['llm_label']==p['label'] and o['parsed_output']['llm_label_reason']==p['reason']
 assert json.loads(r['messages'][-1]['content'])['cross_version_matching']==by_fact[i]
 assert by_fact[i]['result'] in ('matched','unmatched')
t={r['warning_id']:r['ground_truth_label'] for r in gt}
c=Counter((t[i],p['label']) for i,p in by_prediction.items())
assert (c['TP','TP'],c['FP','TP'],c['TP','FP'],c['FP','FP'])==(26,87,28,886)
assert all(sha(folder/name)==hash for name,hash in read(folder/'release_hashes.json').items())
print('EvoGuidance: 1027 unique aligned warnings; TP=26 FP=87 FN=28 TN=886')
