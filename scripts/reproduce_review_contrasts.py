"""Recompute the extension-design contrasts from released aggregate rows (offline).

Reads runs/review_v1/traffic_arm_aggregates.json and the primary-experiment summaries,
recomputes paired contrasts, sign-flip p-values, Holm adjustment and the label audit,
and compares them with runs/review_v1/analysis.json. No SUMO run, credentials or model call.
Writes outputs/reproduced_review_contrasts.json.
"""
import json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import review_r1 as M
from review_common import load,save

def main():
 rows=load(ROOT/'runs/review_v1/traffic_arm_aggregates.json')
 for src,key in [(ROOT/'runs/city_policy_bridge_v1/summary.json','qwen3_api'),(ROOT/'runs/city_policy_local_v1/summary.json','phi4')]:
  for r in load(src):
   if r['policy'] in ('none','rules') and key=='phi4':continue
   rows.append(dict(r,design='published',model=None if r['policy'] in ('none','rules') else key,link_label='p6e300'))
 ref=load(ROOT/'runs/review_v1/analysis.json')['contrasts'];out={};worst=0.0
 for k in ref:
  design,link=k.split(':');c=M.contrasts(rows,design,link);out[k]=c
  for a,b in zip(c,ref[k]):
   for m in M.METRICS:worst=max(worst,abs(a[m]['mean']-b[m]['mean']),max(abs(x-y) for x,y in zip(a[m]['ci95'],b[m]['ci95'])))
 target=ROOT/'outputs';target.mkdir(exist_ok=True);save(target/'reproduced_review_contrasts.json',out)
 print(f'families: {len(out)}; contrasts: {sum(len(v) for v in out.values())}; largest absolute difference from analysis.json: {worst:.6f}')
if __name__=='__main__':main()
