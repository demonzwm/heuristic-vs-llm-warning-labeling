"""Validate the frozen GPT-6 Sol independent baseline without an API call."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
requests=json.loads((ROOT/'03_llm/gpt/inputs/baseline_requests_1027.json').read_text(encoding='utf-8'))
responses=json.loads((ROOT/'03_llm/gpt/results/gpt_6_sol_baseline_responses_1027.json').read_text(encoding='utf-8'))
predictions=json.loads((ROOT/'03_llm/gpt/results/gpt_6_sol_baseline_predictions_1027.json').read_text(encoding='utf-8'))
assert all(len(rows)==len({r['warning_id'] for r in rows})==1027 for rows in (requests,responses,predictions))
assert {r['warning_id'] for r in requests}=={r['warning_id'] for r in responses}=={r['warning_id'] for r in predictions}
rby={r['warning_id']:r for r in responses};pby={r['warning_id']:r for r in predictions}
for q in requests:
 i=q['warning_id'];r=rby[i];p=pby[i]
 assert q['model']==p['model']=='gpt-6-sol'
 assert q['request_sha256']==r['request_sha256']==p['request_sha256']
 assert r['status']=='success' and r['parsed_output']['label']==p['label'] and p['label'] in ('TP','FP')
print('Validated 1,027 GPT-6 Sol independent baseline requests and predictions.')
