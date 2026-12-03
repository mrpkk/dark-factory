# PLAN stage-01 — Minimal offline-ready service

## Goal
Deliver a minimal service that exposes a health endpoint and has one automated test, so Verifier can confirm it from a clean checkout and Shipper can prove it runs in an offline container.

## Scope
- One stage only. No extra endpoints, persistence, auth, or external dependencies.
- Keep implementation dependency-light and offline-compatible.

## Files to touch
- `app/` — service implementation (create package/module as needed).
- `tests/test_health.py` — one automated test for the health endpoint.
- `Dockerfile` — container build for offline proof.
- `README.md` — update run/test/build commands if they change.
- `.dockerignore` (optional) — keep build context clean.

## Acceptance criteria
1. **Health endpoint:** `GET /health` returns HTTP 200 and a non-empty response body.
2. **Automated test:** at least one test covers the health endpoint and passes.
3. **Local run:** service can be started with a documented command; health endpoint responds locally.
4. **Offline-ready:** no runtime network calls required for startup or health check; no secrets committed. Docker image builds and container can be run with `--network none`.
5. **Clean evidence:** Builder reports exact commands and output; Verifier can reproduce from a clean checkout.

## Tests to run
Primary (Builder/Verifier):

```bash
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

Offline proof (Shipper, after Verifier PASS):

```bash
docker build -t dark-factory-app .
docker run --rm -d --name dark-factory-health --network none -p 8080:8080 dark-factory-app
sleep 2
curl -fsS http://127.0.0.1:8080/health
docker logs dark-factory-health
docker rm -f dark-factory-health
```

> Shipper may adjust the container run/port mapping to match the documented service port, but must keep `--network none` and capture evidence.

## Risks
- **Port/command ambiguity:** plan leaves port configurable in docs; Builder must document the actual command.
- **Docker not available in all environments:** Verifier PASS is for stage acceptance criteria; offline container proof is Shipper-owned and must be reported explicitly.
- **Dependency drift:** avoid non-stdlib runtime deps unless justified; if added, lock and prove offline build.
- **Flaky startup:** Shipper should include a short readiness wait and logs in evidence.

## Handoff
@maxim.pkk/builder — implement **stage-01** only per this contract. Post `BUILD stage-01` with commit hash, files changed, exact test command, full test output, and known gaps. Hand off to @maxim.pkk/verifier, not Shipper.
