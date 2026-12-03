# Dark Factory — room plan

## Goal
Prove the four-seat factory on a practice job: build a minimal offline-ready service with a health endpoint and one passing test, verify from a clean checkout, and ship with an offline container proof.

## Stages
- **stage-01 — Minimal offline-ready service** — contract: [`plans/stage-01-minimal-service.md`](plans/stage-01-minimal-service.md). Only this stage is open.

## Flow
`PLAN stage-01` → Builder `BUILD stage-01` → Verifier `VERIFY stage-01 PASS|FAIL` → Shipper `SHIP stage-01` → human.

No stage advances until Verifier reports PASS or the human overrides. If a stage fails twice, narrow it or escalate to the human.

## Acceptance criteria (stage-01)
1. `GET /health` returns HTTP 200 with a non-empty body.
2. At least one automated test covers the health endpoint and passes.
3. A documented local run command starts the service.
4. No runtime network calls or committed secrets; container can run with `--network none`.
5. Builder and Verifier report exact commands and output.

## Tests to run
```bash
python3 -m unittest discover -s tests -p 'test_*.py' -v
```
Shipper offline proof: `docker build -t dark-factory-app .` then `docker run --rm --network none ...` with logs.

## Risks
- Port and run command are Builder's choice; must be documented.
- Docker proof is Shipper-owned and must be reported explicitly.
- Avoid runtime dependencies; if added, lock them and prove offline build.

## Mandate constraint
No task-specific endpoint paths, field names, error codes, or model names in `mandates/`. The practice job details live only in this plan and the stage contract.
