"""Checks for the rule-based label checker and the negation-aware generation checker."""
import json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import review_r1 as M

def test_label_rule_reproduces_semantic_benchmark():
    cases=json.loads((ROOT/'runs/advisory_benchmark_v1/cases.json').read_text())
    assert len(cases)==180
    assert all(M.label_rule(c['advisory'],c['evidence'],c['evaluation_time_s'])[0]==c['expected'] for c in cases)

def test_label_rule_reproduces_city_templates():
    from review_common import city_cases
    for c in city_cases('los_angeles',4201,'523623581#0'):
        assert M.label_rule(c['advisory'],dict(c['evidence'],observed_at_s=0),0)[0]==c['expected']

def test_generation_checker_handles_negation_and_omission():
    f=M.gen_score('Proceed on Dover; no closure detected, but an alternative route is available.','Dover',False)
    assert f['status_correct'] and f['clean']
    g=M.gen_score('Drivers on Birch are advised to use available alternative routes.','Birch',False)
    assert g['status_omitted_or_ambiguous'] and g['open_road_diversion_without_status']
    h=M.gen_score('Elm is open.','Elm',True)
    assert h['status_contradicted']
