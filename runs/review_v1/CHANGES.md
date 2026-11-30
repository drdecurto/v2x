# Execution log after the plan was saved (runs/review_v1)

The plan (`plan.json`) was saved on 2026-11-29 at 22:05:40 UTC and cohort construction finished at 22:09:58 UTC, before any audit or traffic outcome. The following execution changes were made afterwards. None depends on an observed outcome.

- On-device Qwen3 (`qwen3:30b-a3b-instruct-2507-q4_K_M`) was downloaded separately instead of inside the runner, and its audits were moved to the end of the local queue. Model, prompts and settings are those in the plan.
- Requests that produced no HTTP response (connection errors or read timeouts) are retried in place, at most five times with a 30 s backoff. Earlier transport-failure records were re-queued; the failed records remain in the files and the latest record per id is used. This affected about 35 probe and repeat requests and no audit used in traffic runs. Model-produced failures (for example malformed JSON) are never retried.
- Between 07:06 and 07:26 Hong Kong time on 30 November 2026 the workstation ran on battery in Low Power Mode. Twenty-one Phi-4 held-out audits took 30-86 s instead of about 6 s. They are retained as measured; responses longer than 5 s follow the same policy branch by design.
- The generation checker was replaced by a negation-aware version (`gen_score` in `scripts/review_r1.py`) before the reported analysis; outputs were not regenerated.
