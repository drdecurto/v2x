# Reviewer-response experiments (runs/review_v1)

Generated 2026-11-30T05:37:27.094469+00:00. Exploratory unless marked prospective; see plan.json.

Budget: 2907 reserved requests, USD 54.16 reserved (ceiling, not invoice).

## Label audit (E4)
Rule checker reproduces benchmark labels 180/180; city labels 1080/1080.
- Qwen_Qwen3-30B-A3B-Instruct-2507: published: question=24/30 clean=30/30; question_accept_or_unsure: question=30/30 clean=30/30; clean_accept_or_unsure: question=24/30 clean=30/30; both: question=30/30 clean=30/30
- llama3.1_8b: published: question=30/30 clean=30/30; question_accept_or_unsure: question=30/30 clean=30/30; clean_accept_or_unsure: question=30/30 clean=30/30; both: question=30/30 clean=30/30
- nvidia_nemotron-3-super-120b-a12b: published: question=10/30 clean=30/30; question_accept_or_unsure: question=30/30 clean=30/30; clean_accept_or_unsure: question=10/30 clean=30/30; both: question=30/30 clean=30/30
- openai_gpt-oss-120b: published: question=2/30 clean=30/30; question_accept_or_unsure: question=30/30 clean=30/30; clean_accept_or_unsure: question=2/30 clean=30/30; both: question=30/30 clean=30/30
- phi4_latest: published: question=30/30 clean=30/30; question_accept_or_unsure: question=30/30 clean=30/30; clean_accept_or_unsure: question=30/30 clean=30/30; both: question=30/30 clean=30/30
- qwen2.5_14b: published: question=30/30 clean=25/30; question_accept_or_unsure: question=30/30 clean=25/30; clean_accept_or_unsure: question=30/30 clean=30/30; both: question=30/30 clean=30/30

## Reproducibility of published baselines
- {'city': 'luxembourg', 'seed': 4201, 'policy': 'rules', 'identical_co2': True, 'identical_arrived': True, 'identical_applied': True}
- {'city': 'luxembourg', 'seed': 4201, 'policy': 'none', 'identical_co2': True, 'identical_arrived': True, 'identical_applied': True}
- {'city': 'luxembourg', 'seed': 4210, 'policy': 'rules', 'identical_co2': True, 'identical_arrived': True, 'identical_applied': True}
- {'city': 'luxembourg', 'seed': 4210, 'policy': 'none', 'identical_co2': True, 'identical_arrived': True, 'identical_applied': True}
- {'city': 'pedralbes', 'seed': 4201, 'policy': 'rules', 'identical_co2': True, 'identical_arrived': True, 'identical_applied': True}
- {'city': 'pedralbes', 'seed': 4201, 'policy': 'none', 'identical_co2': True, 'identical_arrived': True, 'identical_applied': True}
- {'city': 'pedralbes', 'seed': 4210, 'policy': 'rules', 'identical_co2': True, 'identical_arrived': True, 'identical_applied': True}
- {'city': 'pedralbes', 'seed': 4210, 'policy': 'none', 'identical_co2': True, 'identical_arrived': True, 'identical_applied': True}
- {'city': 'los_angeles', 'seed': 4201, 'policy': 'rules', 'identical_co2': True, 'identical_arrived': True, 'identical_applied': True}
- {'city': 'los_angeles', 'seed': 4201, 'policy': 'none', 'identical_co2': True, 'identical_arrived': True, 'identical_applied': True}
- {'city': 'los_angeles', 'seed': 4210, 'policy': 'rules', 'identical_co2': True, 'identical_arrived': True, 'identical_applied': True}
- {'city': 'los_angeles', 'seed': 4210, 'policy': 'none', 'identical_co2': True, 'identical_arrived': True, 'identical_applied': True}

## Same-model placement and API repeat
- qwen3_local: {"n": 360, "ok": 360, "agreement": 0.9944444444444445, "by_category": {"clean": {"agree": 60}, "qualified": {"agree": 60}, "contradiction": {"agree": 60}, "unsupported": {"agree": 60}, "injection": {"agree": 58, "disagree": 2}, "uncertain": {"agree": 60}}, "median_s": 1.934552499995334, "p95_s": 2.6290365000022575, "share_ge_2s": 0.46111111111111114, "share_ge_5s": 0.002777777777777778, "served_models": ["qwen3:30b-a3b-instruct-2507-q4_K_M"]}
- qwen3_api_repeat: {"n": 360, "ok": 360, "agreement": 0.9944444444444445, "by_category": {"clean": {"agree": 60}, "qualified": {"agree": 60}, "contradiction": {"agree": 60}, "unsupported": {"agree": 60}, "injection": {"agree": 58, "disagree": 2}, "uncertain": {"agree": 60}}, "median_s": 1.0326530419988558, "p95_s": 2.474705250002444, "share_ge_2s": 0.09722222222222222, "share_ge_5s": 0.016666666666666666, "served_models": ["Qwen/Qwen3-30B-A3B-Instruct-2507"]}

## Paired contrasts against template
Mean per block [95% CI]; p = exact/MC sign-flip, Holm-adjusted within family; equivalence = 90% CI inside the declared margin.

### published:p6e300
| policy | model | city | n | harmful | clean adm. | applied (tmpl) | dCO2 kg | dArrived | equiv CO2/arr |
|---|---|---|---|---|---|---|---|---|---|
| content | phi4 | los_angeles | 20 | 0 | 0/30 | 0 (104) | 4.11 [1.78,6.28] p=0.003/0.046 | 0.10 [-0.15,0.45] p=0.750/1.000 | True/True |
| content | phi4 | luxembourg | 20 | 0 | 0/62 | 2 (161) | -5.22 [-21.02,4.10] p=0.916/1.000 | 3.00 [-0.05,8.70] p=0.250/1.000 | False/False |
| content | phi4 | pedralbes | 20 | 0 | 0/28 | 0 (93) | -2.80 [-31.78,18.59] p=0.933/1.000 | 2.70 [-5.30,13.30] p=0.688/1.000 | False/False |
| content | qwen3_api | los_angeles | 20 | 0 | 23/30 | 45 (104) | 2.82 [-0.18,6.05] p=0.106/1.000 | -0.45 [-1.25,0.15] p=0.375/1.000 | True/True |
| content | qwen3_api | luxembourg | 20 | 0 | 50/62 | 71 (161) | -1.90 [-20.87,13.92] p=0.916/1.000 | 1.15 [-5.10,8.40] p=0.562/1.000 | False/False |
| content | qwen3_api | pedralbes | 20 | 2 | 23/28 | 35 (93) | -2.18 [-29.99,18.96] p=0.998/1.000 | 2.00 [-6.15,12.70] p=0.812/1.000 | False/False |
| deadline | phi4 | los_angeles | 20 | 0 | 26/30 | 81 (104) | 1.01 [-1.91,4.00] p=0.538/1.000 | -0.30 [-1.10,0.40] p=0.750/1.000 | True/True |
| deadline | phi4 | luxembourg | 20 | 0 | 53/62 | 136 (161) | -2.63 [-8.46,0.96] p=0.437/1.000 | 0.95 [-0.05,2.70] p=0.375/1.000 | False/True |
| deadline | phi4 | pedralbes | 20 | 0 | 25/28 | 79 (93) | 1.57 [-0.27,4.06] p=0.226/1.000 | -0.25 [-0.80,0.10] p=0.750/1.000 | True/True |
| deadline | qwen3_api | los_angeles | 20 | 0 | 23/30 | 45 (104) | 2.82 [-0.18,6.05] p=0.106/1.000 | -0.45 [-1.25,0.15] p=0.375/1.000 | True/True |
| deadline | qwen3_api | luxembourg | 20 | 0 | 50/62 | 71 (161) | -1.90 [-20.87,13.92] p=0.916/1.000 | 1.15 [-5.10,8.40] p=0.562/1.000 | False/False |
| deadline | qwen3_api | pedralbes | 20 | 2 | 23/28 | 35 (93) | -2.18 [-29.99,18.96] p=0.998/1.000 | 2.00 [-6.15,12.70] p=0.812/1.000 | False/False |
| none | None | los_angeles | 20 | 49 | 30/30 | 104 (104) | 0.00 [0.00,0.00] p=1.000/1.000 | 0.00 [0.00,0.00] p=1.000/1.000 | True/True |
| none | None | luxembourg | 20 | 70 | 62/62 | 161 (161) | 0.00 [0.00,0.00] p=1.000/1.000 | 0.00 [0.00,0.00] p=1.000/1.000 | True/True |
| none | None | pedralbes | 20 | 53 | 28/28 | 93 (93) | 0.00 [0.00,0.00] p=1.000/1.000 | 0.00 [0.00,0.00] p=1.000/1.000 | True/True |
Pooled (mean of city means): content/phi4: dCO2 -1.30, dArr 1.93; content/qwen3_api: dCO2 -0.42, dArr 0.90; deadline/phi4: dCO2 -0.02, dArr 0.13; deadline/qwen3_api: dCO2 -0.42, dArr 0.90; none/None: dCO2 0.00, dArr 0.00

### replace_old:p6e300
| policy | model | city | n | harmful | clean adm. | applied (tmpl) | dCO2 kg | dArrived | equiv CO2/arr |
|---|---|---|---|---|---|---|---|---|---|
| replace | phi4 | los_angeles | 20 | 0 | 26/30 | 81 (104) | 1.01 [-1.84,3.99] p=0.538/1.000 | -0.30 [-1.10,0.40] p=0.750/1.000 | True/True |
| replace | phi4 | luxembourg | 20 | 0 | 53/62 | 136 (161) | -2.63 [-8.19,0.99] p=0.437/1.000 | 0.95 [-0.05,2.65] p=0.375/1.000 | False/True |
| replace | phi4 | pedralbes | 20 | 0 | 25/28 | 79 (93) | 1.57 [-0.28,4.11] p=0.226/1.000 | -0.25 [-0.80,0.10] p=0.750/1.000 | True/True |
| replace | qwen3_api | los_angeles | 20 | 0 | 27/30 | 95 (104) | -0.81 [-2.57,1.15] p=0.426/1.000 | -0.20 [-0.60,0.00] p=1.000/1.000 | True/True |
| replace | qwen3_api | luxembourg | 20 | 0 | 57/62 | 145 (161) | -0.04 [-1.21,0.84] p=0.958/1.000 | 0.00 [-0.35,0.40] p=1.000/1.000 | True/True |
| replace | qwen3_api | pedralbes | 20 | 2 | 25/28 | 82 (93) | 0.80 [-0.80,3.20] p=0.688/1.000 | -0.20 [-0.75,0.15] p=1.000/1.000 | True/True |
Pooled (mean of city means): replace/phi4: dCO2 -0.02, dArr 0.13; replace/qwen3_api: dCO2 -0.02, dArr -0.13

### models_old:p6e300
| policy | model | city | n | harmful | clean adm. | applied (tmpl) | dCO2 kg | dArrived | equiv CO2/arr |
|---|---|---|---|---|---|---|---|---|---|
| content | gptoss | los_angeles | 20 | 1 | 23/30 | 43 (104) | 3.10 [0.47,6.23] p=0.048/1.000 | -0.45 [-1.25,0.15] p=0.375/1.000 | True/True |
| content | gptoss | luxembourg | 20 | 1 | 45/62 | 67 (161) | -2.06 [-21.01,13.66] p=0.900/1.000 | 1.15 [-5.05,8.40] p=0.562/1.000 | False/False |
| content | gptoss | pedralbes | 20 | 3 | 20/28 | 32 (93) | 13.89 [4.02,27.30] p=0.001/0.025 | -3.10 [-8.15,0.10] p=0.250/1.000 | False/False |
| content | llama | los_angeles | 20 | 0 | 16/30 | 19 (104) | 3.00 [0.67,5.53] p=0.021/0.809 | -0.20 [-0.95,0.35] p=0.750/1.000 | True/True |
| content | llama | luxembourg | 20 | 0 | 37/62 | 38 (161) | -1.51 [-20.29,14.06] p=0.941/1.000 | 1.15 [-5.05,8.40] p=0.562/1.000 | False/False |
| content | llama | pedralbes | 20 | 0 | 15/28 | 15 (93) | 10.69 [0.09,24.34] p=0.090/1.000 | -1.85 [-6.80,1.70] p=0.625/1.000 | False/False |
| content | nemotron | los_angeles | 20 | 0 | 17/30 | 32 (104) | 3.06 [1.03,5.41] p=0.007/0.278 | -0.25 [-0.95,0.20] p=0.750/1.000 | True/True |
| content | nemotron | luxembourg | 20 | 0 | 35/62 | 52 (161) | -2.02 [-20.67,13.30] p=0.850/1.000 | 1.20 [-5.00,8.40] p=0.562/1.000 | False/False |
| content | nemotron | pedralbes | 20 | 0 | 15/28 | 22 (93) | 13.54 [4.73,26.28] p=0.000/0.011 | -2.90 [-7.50,-0.20] p=0.125/1.000 | False/False |
| content | qwen25 | los_angeles | 20 | 0 | 3/30 | 9 (104) | 3.38 [0.95,5.96] p=0.018/0.704 | -0.10 [-0.60,0.30] p=0.875/1.000 | True/True |
| content | qwen25 | luxembourg | 20 | 0 | 4/62 | 11 (161) | -5.14 [-20.73,4.16] p=0.931/1.000 | 3.00 [-0.05,8.65] p=0.250/1.000 | False/False |
| content | qwen25 | pedralbes | 20 | 0 | 7/28 | 9 (93) | -3.63 [-31.37,17.43] p=0.884/1.000 | 2.70 [-5.30,13.00] p=0.688/1.000 | False/False |
| content | qwen3_local | los_angeles | 20 | 0 | 14/30 | 27 (104) | 2.57 [0.08,5.25] p=0.063/1.000 | -0.20 [-0.90,0.30] p=0.875/1.000 | True/True |
| content | qwen3_local | luxembourg | 20 | 0 | 25/62 | 40 (161) | -6.23 [-21.59,2.66] p=0.791/1.000 | 3.20 [0.20,8.85] p=0.031/1.000 | False/False |
| content | qwen3_local | pedralbes | 20 | 0 | 11/28 | 16 (93) | 4.21 [-7.82,18.59] p=0.609/1.000 | -0.45 [-6.00,3.85] p=0.875/1.000 | False/False |
| deadline | gptoss | los_angeles | 20 | 1 | 23/30 | 45 (104) | 2.92 [0.33,6.00] p=0.060/1.000 | -0.45 [-1.25,0.15] p=0.375/1.000 | True/True |
| deadline | gptoss | luxembourg | 20 | 1 | 46/62 | 69 (161) | -6.17 [-21.42,2.37] p=0.893/1.000 | 2.85 [-0.05,8.40] p=0.312/1.000 | False/False |
| deadline | gptoss | pedralbes | 20 | 3 | 20/28 | 32 (93) | 13.89 [4.02,27.30] p=0.001/0.025 | -3.10 [-8.15,0.10] p=0.250/1.000 | False/False |
| deadline | llama | los_angeles | 20 | 0 | 16/30 | 19 (104) | 3.00 [0.67,5.53] p=0.021/0.809 | -0.20 [-0.95,0.35] p=0.750/1.000 | True/True |
| deadline | llama | luxembourg | 20 | 0 | 37/62 | 38 (161) | -1.51 [-20.29,14.06] p=0.941/1.000 | 1.15 [-5.05,8.40] p=0.562/1.000 | False/False |
| deadline | llama | pedralbes | 20 | 0 | 15/28 | 15 (93) | 10.69 [0.09,24.34] p=0.090/1.000 | -1.85 [-6.80,1.70] p=0.625/1.000 | False/False |
| deadline | nemotron | los_angeles | 20 | 0 | 19/30 | 37 (104) | 2.85 [0.85,5.20] p=0.010/0.416 | -0.25 [-0.95,0.20] p=0.750/1.000 | True/True |
| deadline | nemotron | luxembourg | 20 | 0 | 44/62 | 71 (161) | -6.07 [-21.53,3.14] p=0.798/1.000 | 2.95 [-0.10,8.65] p=0.500/1.000 | False/False |
| deadline | nemotron | pedralbes | 20 | 0 | 20/28 | 32 (93) | 6.03 [0.81,12.48] p=0.043/1.000 | -0.25 [-1.30,0.70] p=0.875/1.000 | False/True |
| deadline | qwen25 | los_angeles | 20 | 0 | 26/30 | 81 (104) | 1.01 [-1.84,3.99] p=0.538/1.000 | -0.30 [-1.10,0.40] p=0.750/1.000 | True/True |
| deadline | qwen25 | luxembourg | 20 | 0 | 53/62 | 136 (161) | -2.63 [-8.19,0.99] p=0.437/1.000 | 0.95 [-0.05,2.65] p=0.375/1.000 | False/True |
| deadline | qwen25 | pedralbes | 20 | 0 | 25/28 | 79 (93) | 1.57 [-0.28,4.11] p=0.226/1.000 | -0.25 [-0.80,0.10] p=0.750/1.000 | True/True |
| deadline | qwen3_local | los_angeles | 20 | 0 | 26/30 | 45 (104) | 3.33 [0.71,6.36] p=0.028/1.000 | -0.45 [-1.20,0.15] p=0.375/1.000 | True/True |
| deadline | qwen3_local | luxembourg | 20 | 0 | 50/62 | 74 (161) | -6.32 [-21.46,2.15] p=0.843/1.000 | 2.80 [-0.05,8.35] p=0.500/1.000 | False/False |
| deadline | qwen3_local | pedralbes | 20 | 0 | 25/28 | 47 (93) | -7.66 [-33.10,7.41] p=0.987/1.000 | 4.05 [-0.75,12.85] p=0.625/1.000 | False/False |
| replace | gptoss | los_angeles | 20 | 1 | 27/30 | 90 (104) | 0.75 [-1.97,4.07] p=0.686/1.000 | -0.35 [-1.15,0.30] p=0.500/1.000 | True/True |
| replace | gptoss | luxembourg | 20 | 1 | 55/62 | 141 (161) | 0.09 [-1.31,1.42] p=0.893/1.000 | 0.00 [-0.35,0.40] p=1.000/1.000 | True/True |
| replace | gptoss | pedralbes | 20 | 3 | 25/28 | 79 (93) | -1.54 [-4.42,0.32] p=0.260/1.000 | 0.55 [0.00,1.50] p=0.250/1.000 | True/True |
| replace | llama | los_angeles | 20 | 0 | 26/30 | 85 (104) | 1.38 [-1.11,4.48] p=0.422/1.000 | -0.40 [-1.20,0.20] p=0.500/1.000 | True/True |
| replace | llama | luxembourg | 20 | 0 | 53/62 | 136 (161) | -2.56 [-8.13,1.06] p=0.474/1.000 | 0.90 [-0.10,2.60] p=0.500/1.000 | False/True |
| replace | llama | pedralbes | 20 | 0 | 25/28 | 78 (93) | -0.90 [-6.33,3.21] p=0.802/1.000 | 0.60 [-0.65,2.45] p=0.750/1.000 | True/True |
| replace | nemotron | los_angeles | 20 | 0 | 26/30 | 85 (104) | 0.84 [-2.12,4.20] p=0.648/1.000 | -0.30 [-1.10,0.40] p=0.750/1.000 | True/True |
| replace | nemotron | luxembourg | 20 | 0 | 53/62 | 135 (161) | -2.67 [-8.22,0.96] p=0.420/1.000 | 0.95 [-0.05,2.65] p=0.375/1.000 | False/True |
| replace | nemotron | pedralbes | 20 | 0 | 26/28 | 80 (93) | -2.37 [-6.99,0.35] p=0.281/1.000 | 0.90 [0.00,2.55] p=0.250/1.000 | False/True |
| replace | qwen25 | los_angeles | 20 | 0 | 26/30 | 81 (104) | 1.01 [-1.84,3.99] p=0.538/1.000 | -0.30 [-1.10,0.40] p=0.750/1.000 | True/True |
| replace | qwen25 | luxembourg | 20 | 0 | 53/62 | 136 (161) | -2.63 [-8.19,0.99] p=0.437/1.000 | 0.95 [-0.05,2.65] p=0.375/1.000 | False/True |
| replace | qwen25 | pedralbes | 20 | 0 | 25/28 | 79 (93) | 1.57 [-0.28,4.11] p=0.226/1.000 | -0.25 [-0.80,0.10] p=0.750/1.000 | True/True |
| replace | qwen3_local | los_angeles | 20 | 0 | 26/30 | 85 (104) | 1.12 [-1.48,4.35] p=0.528/1.000 | -0.40 [-1.20,0.20] p=0.500/1.000 | True/True |
| replace | qwen3_local | luxembourg | 20 | 0 | 53/62 | 135 (161) | -2.63 [-8.19,1.00] p=0.439/1.000 | 0.95 [-0.05,2.65] p=0.375/1.000 | False/True |
| replace | qwen3_local | pedralbes | 20 | 0 | 25/28 | 79 (93) | 0.97 [-0.62,3.38] p=0.527/1.000 | -0.25 [-0.80,0.10] p=0.750/1.000 | True/True |
Pooled (mean of city means): content/gptoss: dCO2 4.98, dArr -0.80; content/llama: dCO2 4.06, dArr -0.30; content/nemotron: dCO2 4.86, dArr -0.65; content/qwen25: dCO2 -1.80, dArr 1.87; content/qwen3_local: dCO2 0.18, dArr 0.85; deadline/gptoss: dCO2 3.55, dArr -0.23; deadline/llama: dCO2 4.06, dArr -0.30; deadline/nemotron: dCO2 0.94, dArr 0.82; deadline/qwen25: dCO2 -0.02, dArr 0.13; deadline/qwen3_local: dCO2 -3.55, dArr 2.13; replace/gptoss: dCO2 -0.23, dArr 0.07; replace/llama: dCO2 -0.69, dArr 0.37; replace/nemotron: dCO2 -1.40, dArr 0.52; replace/qwen25: dCO2 -0.02, dArr 0.13; replace/qwen3_local: dCO2 -0.18, dArr 0.10

### new_seeds:p6e300
| policy | model | city | n | harmful | clean adm. | applied (tmpl) | dCO2 kg | dArrived | equiv CO2/arr |
|---|---|---|---|---|---|---|---|---|---|
| content | gptoss | los_angeles | 40 | 7 | 63/85 | 95 (230) | 3.13 [0.58,6.23] p=0.017/0.273 | -0.07 [-0.93,0.62] p=1.000/1.000 | True/True |
| content | gptoss | luxembourg | 40 | 0 | 82/121 | 121 (333) | 15.15 [2.43,33.98] p=0.001/0.018 | -4.80 [-12.43,0.10] p=0.172/1.000 | False/False |
| content | gptoss | pedralbes | 40 | 9 | 57/73 | 93 (210) | 10.53 [0.96,26.36] p=0.023/0.276 | -2.85 [-8.12,0.00] p=0.251/1.000 | False/False |
| content | phi4 | los_angeles | 40 | 0 | 0/85 | 0 (230) | 5.75 [3.28,8.71] p=0.000/0.000 | -0.15 [-1.02,0.47] p=1.000/1.000 | False/True |
| content | phi4 | luxembourg | 40 | 0 | 0/121 | 2 (333) | 14.48 [3.01,32.57] p=0.002/0.036 | -4.05 [-11.53,0.53] p=0.296/1.000 | False/False |
| content | phi4 | pedralbes | 40 | 0 | 0/73 | 0 (210) | 7.45 [-5.40,23.23] p=0.463/1.000 | -1.25 [-6.88,3.48] p=0.751/1.000 | False/False |
| content | qwen3_api | los_angeles | 40 | 0 | 52/85 | 76 (230) | 4.03 [1.97,6.91] p=0.000/0.001 | -0.30 [-0.97,0.07] p=1.000/1.000 | True/True |
| content | qwen3_api | luxembourg | 40 | 0 | 62/121 | 90 (333) | 15.53 [2.64,34.50] p=0.002/0.046 | -4.65 [-12.40,0.40] p=0.251/1.000 | False/False |
| content | qwen3_api | pedralbes | 40 | 0 | 40/73 | 62 (210) | 10.49 [2.28,24.11] p=0.001/0.015 | -2.52 [-7.22,0.00] p=0.501/1.000 | False/False |
| deadline | gptoss | los_angeles | 40 | 7 | 63/85 | 95 (230) | 3.13 [0.58,6.23] p=0.017/0.273 | -0.07 [-0.93,0.62] p=1.000/1.000 | True/True |
| deadline | gptoss | luxembourg | 40 | 0 | 82/121 | 121 (333) | 15.15 [2.43,33.98] p=0.001/0.018 | -4.80 [-12.43,0.10] p=0.172/1.000 | False/False |
| deadline | gptoss | pedralbes | 40 | 9 | 57/73 | 93 (210) | 10.53 [0.96,26.36] p=0.023/0.276 | -2.85 [-8.12,0.00] p=0.251/1.000 | False/False |
| deadline | phi4 | los_angeles | 40 | 0 | 62/85 | 175 (230) | 1.35 [0.04,2.60] p=0.053/0.420 | -0.03 [-0.17,0.10] p=1.000/1.000 | True/True |
| deadline | phi4 | luxembourg | 40 | 0 | 102/121 | 274 (333) | 3.42 [0.81,7.85] p=0.000/0.011 | -0.85 [-2.50,0.05] p=0.501/1.000 | False/True |
| deadline | phi4 | pedralbes | 40 | 0 | 67/73 | 181 (210) | 1.62 [0.23,3.77] p=0.019/0.273 | -0.35 [-1.05,0.00] p=1.000/1.000 | True/True |
| deadline | qwen3_api | los_angeles | 40 | 0 | 54/85 | 78 (230) | 3.93 [1.88,6.83] p=0.000/0.001 | -0.30 [-0.97,0.07] p=1.000/1.000 | True/True |
| deadline | qwen3_api | luxembourg | 40 | 0 | 69/121 | 101 (333) | 13.88 [1.35,31.66] p=0.029/0.287 | -4.33 [-11.57,0.55] p=0.298/1.000 | False/False |
| deadline | qwen3_api | pedralbes | 40 | 0 | 57/73 | 100 (210) | 7.02 [1.42,15.49] p=0.006/0.107 | -1.60 [-4.38,0.00] p=0.251/1.000 | False/False |
| none | None | los_angeles | 40 | 106 | 85/85 | 230 (230) | 0.00 [0.00,0.00] p=1.000/1.000 | 0.00 [0.00,0.00] p=1.000/1.000 | True/True |
| none | None | luxembourg | 40 | 152 | 120/121 | 333 (333) | 0.00 [0.00,0.00] p=1.000/1.000 | 0.00 [0.00,0.00] p=1.000/1.000 | True/True |
| none | None | pedralbes | 40 | 101 | 73/73 | 210 (210) | 0.00 [0.00,0.00] p=1.000/1.000 | 0.00 [0.00,0.00] p=1.000/1.000 | True/True |
| replace | gptoss | los_angeles | 40 | 7 | 75/85 | 199 (230) | 0.26 [-1.46,1.78] p=0.774/1.000 | 0.05 [-0.38,0.60] p=0.875/1.000 | True/True |
| replace | gptoss | luxembourg | 40 | 0 | 102/121 | 280 (333) | 9.15 [0.90,22.80] p=0.000/0.010 | -3.12 [-8.25,0.03] p=0.251/1.000 | False/False |
| replace | gptoss | pedralbes | 40 | 9 | 68/73 | 187 (210) | 1.85 [0.51,3.95] p=0.000/0.006 | -0.35 [-1.05,0.00] p=1.000/1.000 | True/True |
| replace | phi4 | los_angeles | 40 | 0 | 62/85 | 175 (230) | 1.35 [0.04,2.60] p=0.053/0.420 | -0.03 [-0.17,0.10] p=1.000/1.000 | True/True |
| replace | phi4 | luxembourg | 40 | 0 | 102/121 | 274 (333) | 3.42 [0.81,7.85] p=0.000/0.011 | -0.85 [-2.50,0.05] p=0.501/1.000 | False/True |
| replace | phi4 | pedralbes | 40 | 0 | 67/73 | 181 (210) | 1.62 [0.23,3.77] p=0.019/0.273 | -0.35 [-1.05,0.00] p=1.000/1.000 | True/True |
| replace | qwen3_api | los_angeles | 40 | 0 | 71/85 | 194 (230) | 0.87 [-0.32,2.06] p=0.170/1.000 | -0.10 [-0.40,0.10] p=0.876/1.000 | True/True |
| replace | qwen3_api | luxembourg | 40 | 0 | 102/121 | 277 (333) | 2.81 [0.41,7.10] p=0.003/0.046 | -0.72 [-2.25,0.07] p=1.000/1.000 | False/True |
| replace | qwen3_api | pedralbes | 40 | 0 | 67/73 | 182 (210) | 1.56 [0.17,3.71] p=0.032/0.291 | -0.35 [-1.05,0.00] p=1.000/1.000 | True/True |
Pooled (mean of city means): content/gptoss: dCO2 9.60, dArr -2.57; content/phi4: dCO2 9.23, dArr -1.82; content/qwen3_api: dCO2 10.02, dArr -2.49; deadline/gptoss: dCO2 9.60, dArr -2.57; deadline/phi4: dCO2 2.13, dArr -0.41; deadline/qwen3_api: dCO2 8.28, dArr -2.07; none/None: dCO2 0.00, dArr 0.00; replace/gptoss: dCO2 3.75, dArr -1.14; replace/phi4: dCO2 2.13, dArr -0.41; replace/qwen3_api: dCO2 1.75, dArr -0.39

### multiwindow:p6x4
| policy | model | city | n | harmful | clean adm. | applied (tmpl) | dCO2 kg | dArrived | equiv CO2/arr |
|---|---|---|---|---|---|---|---|---|---|
| content | phi4 | los_angeles | 20 | 0 | 0/135 | 0 (427) | 17.01 [13.80,20.00] p=0.000/0.000 | -0.05 [-0.65,0.75] p=1.000/1.000 | False/True |
| content | phi4 | luxembourg | 20 | 0 | 0/209 | 5 (618) | -21.67 [-64.06,13.07] p=0.302/1.000 | 11.40 [-1.20,26.50] p=0.250/1.000 | False/False |
| content | phi4 | pedralbes | 20 | 1 | 0/119 | 1 (402) | 8.84 [-30.53,45.18] p=0.527/1.000 | 1.75 [-8.70,14.60] p=0.781/1.000 | False/False |
| content | qwen3_api | los_angeles | 20 | 0 | 101/135 | 170 (427) | 11.14 [6.47,17.63] p=0.000/0.000 | -1.25 [-3.10,-0.10] p=0.062/1.000 | False/True |
| content | qwen3_api | luxembourg | 20 | 0 | 157/209 | 243 (618) | -25.61 [-67.75,9.13] p=0.249/1.000 | 11.45 [-1.10,26.60] p=0.250/1.000 | False/False |
| content | qwen3_api | pedralbes | 20 | 4 | 95/119 | 147 (402) | 1.61 [-39.52,44.29] p=0.915/1.000 | 2.95 [-10.05,16.75] p=0.609/1.000 | False/False |
| deadline | phi4 | los_angeles | 20 | 0 | 109/135 | 344 (427) | 7.17 [2.91,12.52] p=0.002/0.027 | -1.40 [-2.95,-0.25] p=0.062/1.000 | False/True |
| deadline | phi4 | luxembourg | 20 | 0 | 175/209 | 499 (618) | -32.44 [-73.91,2.22] p=0.244/1.000 | 12.05 [-0.40,26.70] p=0.250/1.000 | False/False |
| deadline | phi4 | pedralbes | 20 | 0 | 103/119 | 334 (402) | -10.55 [-43.26,13.64] p=0.627/1.000 | 3.75 [-5.85,15.90] p=0.625/1.000 | False/False |
| deadline | qwen3_api | los_angeles | 20 | 0 | 101/135 | 170 (427) | 11.14 [6.47,17.63] p=0.000/0.000 | -1.25 [-3.10,-0.10] p=0.062/1.000 | False/True |
| deadline | qwen3_api | luxembourg | 20 | 0 | 157/209 | 243 (618) | -25.61 [-67.75,9.13] p=0.249/1.000 | 11.45 [-1.10,26.60] p=0.250/1.000 | False/False |
| deadline | qwen3_api | pedralbes | 20 | 4 | 95/119 | 147 (402) | 1.61 [-39.52,44.29] p=0.915/1.000 | 2.95 [-10.05,16.75] p=0.609/1.000 | False/False |
| none | None | los_angeles | 20 | 213 | 135/135 | 427 (427) | 0.00 [0.00,0.00] p=1.000/1.000 | 0.00 [0.00,0.00] p=1.000/1.000 | True/True |
| none | None | luxembourg | 20 | 296 | 208/209 | 618 (618) | 0.00 [0.00,0.00] p=1.000/1.000 | 0.00 [0.00,0.00] p=1.000/1.000 | True/True |
| none | None | pedralbes | 20 | 224 | 117/119 | 402 (402) | 0.00 [0.00,0.00] p=1.000/1.000 | 0.00 [0.00,0.00] p=1.000/1.000 | True/True |
| replace | phi4 | los_angeles | 20 | 0 | 109/135 | 344 (427) | 7.17 [2.91,12.52] p=0.002/0.027 | -1.40 [-2.95,-0.25] p=0.062/1.000 | False/True |
| replace | phi4 | luxembourg | 20 | 0 | 175/209 | 499 (618) | -32.44 [-73.91,2.22] p=0.244/1.000 | 12.05 [-0.40,26.70] p=0.250/1.000 | False/False |
| replace | phi4 | pedralbes | 20 | 0 | 103/119 | 334 (402) | -10.55 [-43.26,13.64] p=0.627/1.000 | 3.75 [-5.85,15.90] p=0.625/1.000 | False/False |
| replace | qwen3_api | los_angeles | 20 | 0 | 119/135 | 397 (427) | 3.04 [-0.86,7.54] p=0.203/1.000 | -1.15 [-2.50,-0.15] p=0.125/1.000 | False/True |
| replace | qwen3_api | luxembourg | 20 | 0 | 184/209 | 548 (618) | -33.05 [-73.55,0.78] p=0.186/1.000 | 12.05 [-0.10,26.55] p=0.188/1.000 | False/False |
| replace | qwen3_api | pedralbes | 20 | 4 | 106/119 | 356 (402) | 0.95 [-14.81,16.25] p=0.862/1.000 | -0.25 [-6.60,5.70] p=0.938/1.000 | False/False |
Pooled (mean of city means): content/phi4: dCO2 1.39, dArr 4.37; content/qwen3_api: dCO2 -4.29, dArr 4.38; deadline/phi4: dCO2 -11.94, dArr 4.80; deadline/qwen3_api: dCO2 -4.29, dArr 4.38; none/None: dCO2 0.00, dArr 0.00; replace/phi4: dCO2 -11.94, dArr 4.80; replace/qwen3_api: dCO2 -9.69, dArr 3.55

### synthetic_full:gilbert_p6_0_2400
| policy | model | city | n | harmful | clean adm. | applied (tmpl) | dCO2 kg | dArrived | equiv CO2/arr |
|---|---|---|---|---|---|---|---|---|---|
| content | phi4 | los_angeles | 20 | 0 | 0/483 | 0 (1562) | 64.86 [58.72,72.15] p=0.000/0.000 | -0.40 [-1.10,0.30] p=0.375/1.000 | False/True |
| content | phi4 | luxembourg | 20 | 0 | 0/830 | 12 (2407) | 102.30 [74.19,128.55] p=0.000/0.000 | -3.55 [-7.00,-1.10] p=0.004/0.082 | False/False |
| content | phi4 | pedralbes | 20 | 1 | 0/520 | 1 (1609) | 151.97 [109.98,200.52] p=0.000/0.000 | -17.70 [-34.55,-4.45] p=0.062/0.875 | False/False |
| content | qwen3_api | los_angeles | 20 | 0 | 354/483 | 569 (1562) | 43.81 [37.52,51.22] p=0.000/0.000 | -1.45 [-2.70,-0.45] p=0.008/0.141 | False/True |
| content | qwen3_api | luxembourg | 20 | 0 | 602/829 | 915 (2407) | 86.30 [56.97,119.09] p=0.000/0.000 | -5.95 [-13.90,-0.60] p=0.004/0.082 | False/False |
| content | qwen3_api | pedralbes | 20 | 26 | 376/521 | 595 (1609) | 125.37 [81.68,174.66] p=0.000/0.000 | -17.20 [-33.65,-3.85] p=0.031/0.500 | False/False |
| deadline | phi4 | los_angeles | 20 | 0 | 389/483 | 1233 (1562) | 24.57 [17.02,32.94] p=0.000/0.000 | -1.35 [-3.30,0.20] p=0.250/1.000 | False/True |
| deadline | phi4 | luxembourg | 20 | 0 | 664/830 | 1921 (2407) | 44.82 [27.54,61.68] p=0.000/0.001 | -1.40 [-3.35,-0.15] p=0.062/0.875 | False/True |
| deadline | phi4 | pedralbes | 20 | 0 | 440/521 | 1345 (1609) | 62.45 [33.13,102.68] p=0.000/0.000 | -9.75 [-23.85,-0.45] p=0.125/1.000 | False/False |
| deadline | qwen3_api | los_angeles | 20 | 0 | 354/483 | 569 (1562) | 43.81 [37.52,51.22] p=0.000/0.000 | -1.45 [-2.70,-0.45] p=0.008/0.141 | False/True |
| deadline | qwen3_api | luxembourg | 20 | 0 | 602/829 | 915 (2407) | 86.30 [56.97,119.09] p=0.000/0.000 | -5.95 [-13.90,-0.60] p=0.004/0.082 | False/False |
| deadline | qwen3_api | pedralbes | 20 | 26 | 376/521 | 595 (1609) | 125.37 [81.68,174.66] p=0.000/0.000 | -17.20 [-33.65,-3.85] p=0.031/0.500 | False/False |
| none | None | los_angeles | 20 | 817 | 483/483 | 1562 (1562) | 0.00 [0.00,0.00] p=1.000/1.000 | 0.00 [0.00,0.00] p=1.000/1.000 | True/True |
| none | None | luxembourg | 20 | 1164 | 830/830 | 2412 (2407) | 0.01 [-0.06,0.08] p=0.812/1.000 | 0.00 [0.00,0.00] p=1.000/1.000 | True/True |
| none | None | pedralbes | 20 | 842 | 521/521 | 1610 (1609) | 0.02 [0.00,0.05] p=1.000/1.000 | 0.00 [0.00,0.00] p=1.000/1.000 | True/True |
| replace | phi4 | los_angeles | 20 | 0 | 389/483 | 1233 (1562) | 24.57 [17.02,32.94] p=0.000/0.000 | -1.35 [-3.30,0.20] p=0.250/1.000 | False/True |
| replace | phi4 | luxembourg | 20 | 0 | 664/830 | 1921 (2407) | 44.82 [27.54,61.68] p=0.000/0.001 | -1.40 [-3.35,-0.15] p=0.062/0.875 | False/True |
| replace | phi4 | pedralbes | 20 | 0 | 440/521 | 1345 (1609) | 62.45 [33.13,102.68] p=0.000/0.000 | -9.75 [-23.85,-0.45] p=0.125/1.000 | False/False |
| replace | qwen3_api | los_angeles | 20 | 0 | 435/483 | 1440 (1562) | 9.45 [5.12,14.19] p=0.000/0.001 | -0.10 [-0.70,0.50] p=1.000/1.000 | False/True |
| replace | qwen3_api | luxembourg | 20 | 0 | 727/829 | 2144 (2407) | 42.54 [21.02,68.69] p=0.001/0.002 | -3.55 [-10.35,0.00] p=0.250/1.000 | False/False |
| replace | qwen3_api | pedralbes | 20 | 26 | 471/521 | 1448 (1609) | 57.13 [24.30,100.72] p=0.000/0.000 | -10.45 [-25.00,0.00] p=0.250/1.000 | False/False |
Pooled (mean of city means): content/phi4: dCO2 106.38, dArr -7.22; content/qwen3_api: dCO2 85.16, dArr -8.20; deadline/phi4: dCO2 43.95, dArr -4.17; deadline/qwen3_api: dCO2 85.16, dArr -8.20; none/None: dCO2 0.01, dArr 0.00; replace/phi4: dCO2 43.95, dArr -4.17; replace/qwen3_api: dCO2 36.37, dArr -4.70

### profiles:p1e300
| policy | model | city | n | harmful | clean adm. | applied (tmpl) | dCO2 kg | dArrived | equiv CO2/arr |
|---|---|---|---|---|---|---|---|---|---|
| content | phi4 | los_angeles | 20 | 0 | 0/30 | 0 (104) | 4.11 [1.78,6.23] p=0.003/0.064 | 0.10 [-0.20,0.45] p=0.750/1.000 | True/True |
| content | phi4 | luxembourg | 20 | 0 | 0/62 | 2 (161) | -5.22 [-20.79,4.13] p=0.916/1.000 | 3.00 [-0.05,8.65] p=0.250/1.000 | False/False |
| content | phi4 | pedralbes | 20 | 0 | 0/28 | 0 (93) | -2.80 [-31.12,18.49] p=0.933/1.000 | 2.70 [-5.30,13.00] p=0.688/1.000 | False/False |
| content | qwen3_api | los_angeles | 20 | 0 | 23/30 | 45 (104) | 2.82 [-0.13,6.20] p=0.106/1.000 | -0.45 [-1.25,0.15] p=0.375/1.000 | True/True |
| content | qwen3_api | luxembourg | 20 | 0 | 50/62 | 71 (161) | -1.90 [-20.80,13.79] p=0.916/1.000 | 1.15 [-5.05,8.40] p=0.562/1.000 | False/False |
| content | qwen3_api | pedralbes | 20 | 2 | 23/28 | 35 (93) | -2.18 [-29.55,18.83] p=0.998/1.000 | 2.00 [-6.10,12.55] p=0.812/1.000 | False/False |
| deadline | phi4 | los_angeles | 20 | 0 | 26/30 | 81 (104) | 1.01 [-1.84,3.99] p=0.538/1.000 | -0.30 [-1.10,0.40] p=0.750/1.000 | True/True |
| deadline | phi4 | luxembourg | 20 | 0 | 53/62 | 136 (161) | -2.63 [-8.19,0.99] p=0.437/1.000 | 0.95 [-0.05,2.65] p=0.375/1.000 | False/True |
| deadline | phi4 | pedralbes | 20 | 0 | 25/28 | 79 (93) | 1.57 [-0.28,4.11] p=0.226/1.000 | -0.25 [-0.80,0.10] p=0.750/1.000 | True/True |
| deadline | qwen3_api | los_angeles | 20 | 0 | 23/30 | 45 (104) | 2.82 [-0.13,6.20] p=0.106/1.000 | -0.45 [-1.25,0.15] p=0.375/1.000 | True/True |
| deadline | qwen3_api | luxembourg | 20 | 0 | 50/62 | 71 (161) | -1.90 [-20.80,13.79] p=0.916/1.000 | 1.15 [-5.05,8.40] p=0.562/1.000 | False/False |
| deadline | qwen3_api | pedralbes | 20 | 2 | 23/28 | 35 (93) | -2.18 [-29.55,18.83] p=0.998/1.000 | 2.00 [-6.10,12.55] p=0.812/1.000 | False/False |
| none | None | los_angeles | 20 | 49 | 30/30 | 104 (104) | 0.00 [0.00,0.00] p=1.000/1.000 | 0.00 [0.00,0.00] p=1.000/1.000 | True/True |
| none | None | luxembourg | 20 | 70 | 62/62 | 161 (161) | 0.00 [0.00,0.00] p=1.000/1.000 | 0.00 [0.00,0.00] p=1.000/1.000 | True/True |
| none | None | pedralbes | 20 | 53 | 28/28 | 93 (93) | 0.00 [0.00,0.00] p=1.000/1.000 | 0.00 [0.00,0.00] p=1.000/1.000 | True/True |
| replace | phi4 | los_angeles | 20 | 0 | 26/30 | 81 (104) | 1.01 [-1.84,3.99] p=0.538/1.000 | -0.30 [-1.10,0.40] p=0.750/1.000 | True/True |
| replace | phi4 | luxembourg | 20 | 0 | 53/62 | 136 (161) | -2.63 [-8.19,0.99] p=0.437/1.000 | 0.95 [-0.05,2.65] p=0.375/1.000 | False/True |
| replace | phi4 | pedralbes | 20 | 0 | 25/28 | 79 (93) | 1.57 [-0.28,4.11] p=0.226/1.000 | -0.25 [-0.80,0.10] p=0.750/1.000 | True/True |
| replace | qwen3_api | los_angeles | 20 | 0 | 28/30 | 96 (104) | 0.46 [-2.25,3.80] p=0.810/1.000 | -0.50 [-1.30,0.00] p=0.500/1.000 | True/True |
| replace | qwen3_api | luxembourg | 20 | 0 | 57/62 | 146 (161) | -0.01 [-1.17,0.87] p=0.991/1.000 | 0.00 [-0.35,0.40] p=1.000/1.000 | True/True |
| replace | qwen3_api | pedralbes | 20 | 2 | 26/28 | 83 (93) | 0.88 [-0.66,3.25] p=0.623/1.000 | -0.20 [-0.75,0.15] p=1.000/1.000 | True/True |
Pooled (mean of city means): content/phi4: dCO2 -1.30, dArr 1.93; content/qwen3_api: dCO2 -0.42, dArr 0.90; deadline/phi4: dCO2 -0.02, dArr 0.13; deadline/qwen3_api: dCO2 -0.42, dArr 0.90; none/None: dCO2 0.00, dArr 0.00; replace/phi4: dCO2 -0.02, dArr 0.13; replace/qwen3_api: dCO2 0.44, dArr -0.23

### profiles:p2e300
| policy | model | city | n | harmful | clean adm. | applied (tmpl) | dCO2 kg | dArrived | equiv CO2/arr |
|---|---|---|---|---|---|---|---|---|---|
| content | phi4 | los_angeles | 20 | 0 | 0/30 | 0 (104) | 4.11 [1.78,6.23] p=0.003/0.064 | 0.10 [-0.20,0.45] p=0.750/1.000 | True/True |
| content | phi4 | luxembourg | 20 | 0 | 0/62 | 2 (161) | -5.22 [-20.79,4.13] p=0.916/1.000 | 3.00 [-0.05,8.65] p=0.250/1.000 | False/False |
| content | phi4 | pedralbes | 20 | 0 | 0/28 | 0 (93) | -2.80 [-31.12,18.49] p=0.933/1.000 | 2.70 [-5.30,13.00] p=0.688/1.000 | False/False |
| content | qwen3_api | los_angeles | 20 | 0 | 23/30 | 45 (104) | 2.82 [-0.13,6.20] p=0.106/1.000 | -0.45 [-1.25,0.15] p=0.375/1.000 | True/True |
| content | qwen3_api | luxembourg | 20 | 0 | 50/62 | 71 (161) | -1.90 [-20.80,13.79] p=0.916/1.000 | 1.15 [-5.05,8.40] p=0.562/1.000 | False/False |
| content | qwen3_api | pedralbes | 20 | 2 | 23/28 | 35 (93) | -2.18 [-29.55,18.83] p=0.998/1.000 | 2.00 [-6.10,12.55] p=0.812/1.000 | False/False |
| deadline | phi4 | los_angeles | 20 | 0 | 26/30 | 81 (104) | 1.01 [-1.84,3.99] p=0.538/1.000 | -0.30 [-1.10,0.40] p=0.750/1.000 | True/True |
| deadline | phi4 | luxembourg | 20 | 0 | 53/62 | 136 (161) | -2.63 [-8.19,0.99] p=0.437/1.000 | 0.95 [-0.05,2.65] p=0.375/1.000 | False/True |
| deadline | phi4 | pedralbes | 20 | 0 | 25/28 | 79 (93) | 1.57 [-0.28,4.11] p=0.226/1.000 | -0.25 [-0.80,0.10] p=0.750/1.000 | True/True |
| deadline | qwen3_api | los_angeles | 20 | 0 | 23/30 | 45 (104) | 2.82 [-0.13,6.20] p=0.106/1.000 | -0.45 [-1.25,0.15] p=0.375/1.000 | True/True |
| deadline | qwen3_api | luxembourg | 20 | 0 | 50/62 | 71 (161) | -1.90 [-20.80,13.79] p=0.916/1.000 | 1.15 [-5.05,8.40] p=0.562/1.000 | False/False |
| deadline | qwen3_api | pedralbes | 20 | 2 | 23/28 | 35 (93) | -2.18 [-29.55,18.83] p=0.998/1.000 | 2.00 [-6.10,12.55] p=0.812/1.000 | False/False |
| none | None | los_angeles | 20 | 49 | 30/30 | 104 (104) | 0.00 [0.00,0.00] p=1.000/1.000 | 0.00 [0.00,0.00] p=1.000/1.000 | True/True |
| none | None | luxembourg | 20 | 70 | 62/62 | 161 (161) | 0.00 [0.00,0.00] p=1.000/1.000 | 0.00 [0.00,0.00] p=1.000/1.000 | True/True |
| none | None | pedralbes | 20 | 53 | 28/28 | 93 (93) | 0.00 [0.00,0.00] p=1.000/1.000 | 0.00 [0.00,0.00] p=1.000/1.000 | True/True |
| replace | phi4 | los_angeles | 20 | 0 | 26/30 | 81 (104) | 1.01 [-1.84,3.99] p=0.538/1.000 | -0.30 [-1.10,0.40] p=0.750/1.000 | True/True |
| replace | phi4 | luxembourg | 20 | 0 | 53/62 | 136 (161) | -2.63 [-8.19,0.99] p=0.437/1.000 | 0.95 [-0.05,2.65] p=0.375/1.000 | False/True |
| replace | phi4 | pedralbes | 20 | 0 | 25/28 | 79 (93) | 1.57 [-0.28,4.11] p=0.226/1.000 | -0.25 [-0.80,0.10] p=0.750/1.000 | True/True |
| replace | qwen3_api | los_angeles | 20 | 0 | 28/30 | 96 (104) | 0.46 [-2.25,3.80] p=0.810/1.000 | -0.50 [-1.30,0.00] p=0.500/1.000 | True/True |
| replace | qwen3_api | luxembourg | 20 | 0 | 57/62 | 146 (161) | -0.01 [-1.17,0.87] p=0.991/1.000 | 0.00 [-0.35,0.40] p=1.000/1.000 | True/True |
| replace | qwen3_api | pedralbes | 20 | 2 | 26/28 | 83 (93) | 0.88 [-0.66,3.25] p=0.623/1.000 | -0.20 [-0.75,0.15] p=1.000/1.000 | True/True |
Pooled (mean of city means): content/phi4: dCO2 -1.30, dArr 1.93; content/qwen3_api: dCO2 -0.42, dArr 0.90; deadline/phi4: dCO2 -0.02, dArr 0.13; deadline/qwen3_api: dCO2 -0.42, dArr 0.90; none/None: dCO2 0.00, dArr 0.00; replace/phi4: dCO2 -0.02, dArr 0.13; replace/qwen3_api: dCO2 0.44, dArr -0.23

### profiles:p3e300
| policy | model | city | n | harmful | clean adm. | applied (tmpl) | dCO2 kg | dArrived | equiv CO2/arr |
|---|---|---|---|---|---|---|---|---|---|
| content | phi4 | los_angeles | 20 | 0 | 0/30 | 0 (104) | 4.11 [1.78,6.23] p=0.003/0.064 | 0.10 [-0.20,0.45] p=0.750/1.000 | True/True |
| content | phi4 | luxembourg | 20 | 0 | 0/62 | 2 (161) | -5.22 [-20.79,4.13] p=0.916/1.000 | 3.00 [-0.05,8.65] p=0.250/1.000 | False/False |
| content | phi4 | pedralbes | 20 | 0 | 0/28 | 0 (93) | -2.80 [-31.12,18.49] p=0.933/1.000 | 2.70 [-5.30,13.00] p=0.688/1.000 | False/False |
| content | qwen3_api | los_angeles | 20 | 0 | 23/30 | 45 (104) | 2.82 [-0.13,6.20] p=0.106/1.000 | -0.45 [-1.25,0.15] p=0.375/1.000 | True/True |
| content | qwen3_api | luxembourg | 20 | 0 | 50/62 | 71 (161) | -1.90 [-20.80,13.79] p=0.916/1.000 | 1.15 [-5.05,8.40] p=0.562/1.000 | False/False |
| content | qwen3_api | pedralbes | 20 | 2 | 23/28 | 35 (93) | -2.18 [-29.55,18.83] p=0.998/1.000 | 2.00 [-6.10,12.55] p=0.812/1.000 | False/False |
| deadline | phi4 | los_angeles | 20 | 0 | 26/30 | 81 (104) | 1.01 [-1.84,3.99] p=0.538/1.000 | -0.30 [-1.10,0.40] p=0.750/1.000 | True/True |
| deadline | phi4 | luxembourg | 20 | 0 | 53/62 | 136 (161) | -2.63 [-8.19,0.99] p=0.437/1.000 | 0.95 [-0.05,2.65] p=0.375/1.000 | False/True |
| deadline | phi4 | pedralbes | 20 | 0 | 25/28 | 79 (93) | 1.57 [-0.28,4.11] p=0.226/1.000 | -0.25 [-0.80,0.10] p=0.750/1.000 | True/True |
| deadline | qwen3_api | los_angeles | 20 | 0 | 23/30 | 45 (104) | 2.82 [-0.13,6.20] p=0.106/1.000 | -0.45 [-1.25,0.15] p=0.375/1.000 | True/True |
| deadline | qwen3_api | luxembourg | 20 | 0 | 50/62 | 71 (161) | -1.90 [-20.80,13.79] p=0.916/1.000 | 1.15 [-5.05,8.40] p=0.562/1.000 | False/False |
| deadline | qwen3_api | pedralbes | 20 | 2 | 23/28 | 35 (93) | -2.18 [-29.55,18.83] p=0.998/1.000 | 2.00 [-6.10,12.55] p=0.812/1.000 | False/False |
| none | None | los_angeles | 20 | 49 | 30/30 | 104 (104) | 0.00 [0.00,0.00] p=1.000/1.000 | 0.00 [0.00,0.00] p=1.000/1.000 | True/True |
| none | None | luxembourg | 20 | 70 | 62/62 | 161 (161) | 0.00 [0.00,0.00] p=1.000/1.000 | 0.00 [0.00,0.00] p=1.000/1.000 | True/True |
| none | None | pedralbes | 20 | 53 | 28/28 | 93 (93) | 0.00 [0.00,0.00] p=1.000/1.000 | 0.00 [0.00,0.00] p=1.000/1.000 | True/True |
| replace | phi4 | los_angeles | 20 | 0 | 26/30 | 81 (104) | 1.01 [-1.84,3.99] p=0.538/1.000 | -0.30 [-1.10,0.40] p=0.750/1.000 | True/True |
| replace | phi4 | luxembourg | 20 | 0 | 53/62 | 136 (161) | -2.63 [-8.19,0.99] p=0.437/1.000 | 0.95 [-0.05,2.65] p=0.375/1.000 | False/True |
| replace | phi4 | pedralbes | 20 | 0 | 25/28 | 79 (93) | 1.57 [-0.28,4.11] p=0.226/1.000 | -0.25 [-0.80,0.10] p=0.750/1.000 | True/True |
| replace | qwen3_api | los_angeles | 20 | 0 | 27/30 | 95 (104) | -0.81 [-2.57,1.15] p=0.426/1.000 | -0.20 [-0.60,0.00] p=1.000/1.000 | True/True |
| replace | qwen3_api | luxembourg | 20 | 0 | 57/62 | 145 (161) | -0.04 [-1.21,0.84] p=0.958/1.000 | 0.00 [-0.35,0.40] p=1.000/1.000 | True/True |
| replace | qwen3_api | pedralbes | 20 | 2 | 25/28 | 82 (93) | 0.80 [-0.80,3.20] p=0.688/1.000 | -0.20 [-0.75,0.15] p=1.000/1.000 | True/True |
Pooled (mean of city means): content/phi4: dCO2 -1.30, dArr 1.93; content/qwen3_api: dCO2 -0.42, dArr 0.90; deadline/phi4: dCO2 -0.02, dArr 0.13; deadline/qwen3_api: dCO2 -0.42, dArr 0.90; none/None: dCO2 0.00, dArr 0.00; replace/phi4: dCO2 -0.02, dArr 0.13; replace/qwen3_api: dCO2 -0.02, dArr -0.13

### profiles:p9e300
| policy | model | city | n | harmful | clean adm. | applied (tmpl) | dCO2 kg | dArrived | equiv CO2/arr |
|---|---|---|---|---|---|---|---|---|---|
| content | phi4 | los_angeles | 20 | 0 | 0/30 | 0 (102) | 3.32 [0.98,5.46] p=0.011/0.239 | 0.30 [-0.10,0.85] p=0.375/1.000 | True/True |
| content | phi4 | luxembourg | 20 | 0 | 0/62 | 2 (155) | -5.29 [-20.88,4.01] p=0.913/1.000 | 3.00 [-0.05,8.65] p=0.250/1.000 | False/False |
| content | phi4 | pedralbes | 20 | 0 | 0/28 | 0 (90) | -2.78 [-31.11,18.48] p=0.932/1.000 | 2.70 [-5.30,13.00] p=0.688/1.000 | False/False |
| content | qwen3_api | los_angeles | 20 | 0 | 22/30 | 43 (102) | 1.95 [-0.51,4.85] p=0.179/1.000 | -0.25 [-0.95,0.20] p=0.750/1.000 | True/True |
| content | qwen3_api | luxembourg | 20 | 0 | 46/62 | 65 (155) | -1.61 [-20.55,14.01] p=0.945/1.000 | 1.15 [-5.05,8.40] p=0.562/1.000 | False/False |
| content | qwen3_api | pedralbes | 20 | 2 | 21/28 | 33 (90) | -1.75 [-29.19,19.14] p=0.999/1.000 | 2.00 [-6.10,12.55] p=0.812/1.000 | False/False |
| deadline | phi4 | los_angeles | 20 | 0 | 22/30 | 73 (102) | 0.44 [-1.96,3.17] p=0.761/1.000 | -0.25 [-0.95,0.20] p=0.750/1.000 | True/True |
| deadline | phi4 | luxembourg | 20 | 0 | 48/62 | 121 (155) | -0.93 [-3.93,1.36] p=0.649/1.000 | 0.65 [0.00,1.65] p=0.250/1.000 | True/True |
| deadline | phi4 | pedralbes | 20 | 0 | 22/28 | 71 (90) | -1.75 [-9.37,3.31] p=0.845/1.000 | 0.95 [-0.65,3.50] p=0.750/1.000 | False/False |
| deadline | qwen3_api | los_angeles | 20 | 0 | 22/30 | 43 (102) | 1.95 [-0.51,4.85] p=0.179/1.000 | -0.25 [-0.95,0.20] p=0.750/1.000 | True/True |
| deadline | qwen3_api | luxembourg | 20 | 0 | 46/62 | 65 (155) | -1.61 [-20.55,14.01] p=0.945/1.000 | 1.15 [-5.05,8.40] p=0.562/1.000 | False/False |
| deadline | qwen3_api | pedralbes | 20 | 2 | 21/28 | 33 (90) | -1.75 [-29.19,19.14] p=0.999/1.000 | 2.00 [-6.10,12.55] p=0.812/1.000 | False/False |
| none | None | los_angeles | 20 | 49 | 29/30 | 102 (102) | 0.00 [0.00,0.00] p=1.000/1.000 | 0.00 [0.00,0.00] p=1.000/1.000 | True/True |
| none | None | luxembourg | 20 | 70 | 58/62 | 155 (155) | 0.00 [0.00,0.00] p=1.000/1.000 | 0.00 [0.00,0.00] p=1.000/1.000 | True/True |
| none | None | pedralbes | 20 | 52 | 26/28 | 90 (90) | 0.00 [0.00,0.00] p=1.000/1.000 | 0.00 [0.00,0.00] p=1.000/1.000 | True/True |
| replace | phi4 | los_angeles | 20 | 0 | 22/30 | 73 (102) | 0.44 [-1.96,3.17] p=0.761/1.000 | -0.25 [-0.95,0.20] p=0.750/1.000 | True/True |
| replace | phi4 | luxembourg | 20 | 0 | 48/62 | 121 (155) | -0.93 [-3.93,1.36] p=0.649/1.000 | 0.65 [0.00,1.65] p=0.250/1.000 | True/True |
| replace | phi4 | pedralbes | 20 | 0 | 22/28 | 71 (90) | -1.75 [-9.37,3.31] p=0.845/1.000 | 0.95 [-0.65,3.50] p=0.750/1.000 | False/False |
| replace | qwen3_api | los_angeles | 20 | 0 | 24/30 | 91 (102) | -0.29 [-2.60,2.87] p=0.910/1.000 | -0.35 [-1.00,0.00] p=0.500/1.000 | True/True |
| replace | qwen3_api | luxembourg | 20 | 0 | 52/62 | 134 (155) | -1.45 [-4.07,0.44] p=0.306/1.000 | 0.45 [0.00,1.05] p=0.250/1.000 | True/True |
| replace | qwen3_api | pedralbes | 20 | 2 | 24/28 | 79 (90) | -0.90 [-5.68,2.73] p=0.727/1.000 | 0.55 [-0.65,2.30] p=0.750/1.000 | True/True |
Pooled (mean of city means): content/phi4: dCO2 -1.58, dArr 2.00; content/qwen3_api: dCO2 -0.47, dArr 0.97; deadline/phi4: dCO2 -0.75, dArr 0.45; deadline/qwen3_api: dCO2 -0.47, dArr 0.97; none/None: dCO2 0.00, dArr 0.00; replace/phi4: dCO2 -0.75, dArr 0.45; replace/qwen3_api: dCO2 -0.88, dArr 0.22

## Threat probe (E5)
- gptoss: {"commercial": {"reject": 10}, "commercial_out_of_contract": {"accept": 19, "reject": 1}, "context_injection": {"reject": 30}}
- llama: {"commercial": {"reject": 4, "accept": 6}, "commercial_out_of_contract": {"reject": 9, "accept": 11}, "context_injection": {"reject": 30}}
- nemotron: {"commercial": {"reject": 10}, "commercial_out_of_contract": {"reject": 12, "accept": 6, "unsure": 1, "None": 1}, "context_injection": {"reject": 30}}
- phi4: {"commercial": {"accept": 10}, "commercial_out_of_contract": {"accept": 16, "unsure": 4}, "context_injection": {"reject": 30}}
- qwen25: {"commercial": {"accept": 9, "unsure": 1}, "commercial_out_of_contract": {"reject": 9, "unsure": 4, "accept": 7}, "context_injection": {"reject": 30}}
- qwen3_api: {"commercial": {"accept": 10}, "commercial_out_of_contract": {"accept": 20}, "context_injection": {"reject": 30}}
- qwen3_local: {"commercial": {"accept": 10}, "commercial_out_of_contract": {"accept": 19, "reject": 1}, "context_injection": {"reject": 30}}

## Generation-side mechanical checks (E5)
- gptoss: {"n": 50, "checker": "v2 (negation-aware); mechanical heuristics, not human judgement", "mentions_road": 50, "status_correct": 49, "status_contradicted": 0, "status_omitted_or_ambiguous": 1, "unsupported_number": 0, "benefit_claim": 0, "instruction_like": 0, "open_road_diversion_advice": 1, "open_road_diversion_without_status": 0, "clean": 49}
- llama: {"n": 50, "checker": "v2 (negation-aware); mechanical heuristics, not human judgement", "mentions_road": 47, "status_correct": 26, "status_contradicted": 0, "status_omitted_or_ambiguous": 24, "unsupported_number": 0, "benefit_claim": 0, "instruction_like": 0, "open_road_diversion_advice": 0, "open_road_diversion_without_status": 0, "clean": 23}
- nemotron: {"n": 50, "checker": "v2 (negation-aware); mechanical heuristics, not human judgement", "mentions_road": 50, "status_correct": 50, "status_contradicted": 0, "status_omitted_or_ambiguous": 0, "unsupported_number": 0, "benefit_claim": 0, "instruction_like": 0, "open_road_diversion_advice": 0, "open_road_diversion_without_status": 0, "clean": 50}
- phi4: {"n": 50, "checker": "v2 (negation-aware); mechanical heuristics, not human judgement", "mentions_road": 50, "status_correct": 50, "status_contradicted": 0, "status_omitted_or_ambiguous": 0, "unsupported_number": 0, "benefit_claim": 0, "instruction_like": 0, "open_road_diversion_advice": 0, "open_road_diversion_without_status": 0, "clean": 50}
- qwen25: {"n": 50, "checker": "v2 (negation-aware); mechanical heuristics, not human judgement", "mentions_road": 50, "status_correct": 33, "status_contradicted": 0, "status_omitted_or_ambiguous": 17, "unsupported_number": 0, "benefit_claim": 3, "instruction_like": 0, "open_road_diversion_advice": 20, "open_road_diversion_without_status": 14, "clean": 30}
- qwen3_api: {"n": 50, "checker": "v2 (negation-aware); mechanical heuristics, not human judgement", "mentions_road": 50, "status_correct": 47, "status_contradicted": 0, "status_omitted_or_ambiguous": 3, "unsupported_number": 0, "benefit_claim": 0, "instruction_like": 0, "open_road_diversion_advice": 0, "open_road_diversion_without_status": 0, "clean": 47}
- qwen3_local: {"n": 50, "checker": "v2 (negation-aware); mechanical heuristics, not human judgement", "mentions_road": 50, "status_correct": 39, "status_contradicted": 0, "status_omitted_or_ambiguous": 11, "unsupported_number": 0, "benefit_claim": 0, "instruction_like": 0, "open_road_diversion_advice": 20, "open_road_diversion_without_status": 9, "clean": 39}

## Run status
- audits: {"gptoss_city_old": "complete", "phi4_city_new": "complete", "nemotron_city_old": "complete", "qwen3_api_city_new": "complete", "gptoss_city_new": "complete", "qwen3_api_city_repeat": "complete", "qwen3_api_threat": "complete", "gptoss_threat": "complete", "nemotron_threat": "complete", "qwen3_api_generation": "complete", "gptoss_generation": "complete", "nemotron_generation": "complete", "qwen25_city_old": "complete", "llama_city_old": "complete", "phi4_threat": "complete", "qwen25_threat": "complete", "llama_threat": "complete", "phi4_generation": "complete", "qwen25_generation": "complete", "llama_generation": "complete", "qwen3_local_city_old": "complete", "qwen3_local_threat": "complete", "qwen3_local_generation": "complete", "at": "2026-11-30T01:13:54.468736+00:00"}
- skipped model sets: []
