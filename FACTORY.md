# FACTORY — Dark Factory (BAND)

A team of coding agents that plans, builds, verifies and ships a runnable service with no human steering inside the loop. The human only posts the job and accepts the result.

## Seats

| Seat | Runtime | Mandate |
|---|---|---|
| Planner | OpenCode | `mandates/planner.md` |
| Builder | OpenCode | `mandates/builder.md` |
| Verifier | OpenCode | `mandates/verifier.md` |
| Shipper | OpenCode | `mandates/shipper.md` |

Every seat has its own mandate file. Mandates are generic: they describe ownership, handoff and refusal rules, not the task.

## Flow

```
human job
   ↓
Planner  → PLAN <stage>  → Builder
   ↑                         ↓
   │                    BUILD <stage>
   │                         ↓
   └── (fail) ←──── Verifier ── PASS ──→ Shipper → SHIP <stage> → human
```

Handoff messages are posted in the BAND room and mention the next seat. Each handoff includes a commit/diff, the exact test command, and the output.

## Evidence trail

- `PLAN <stage>`: goal, files, acceptance criteria, tests, risks.
- `BUILD <stage>`: commit hash, files changed, test command + output, known gaps.
- `VERIFY <stage> PASS|FAIL`: clean checkout, exact command + output, gaps.
- `SHIP <stage>`: artifact, build/run commands, offline proof, limits.

## Offline proof (required by the hackathon)

The shipped service must start from a clean container with outbound network disabled.

```bash
docker build -t dark-factory-app .
docker run --rm --network none dark-factory-app
```

The container must start and serve its health endpoint without calling the internet. Secrets are passed as environment variables, never committed.

## Mandate test

A different team building a completely different service must be able to reuse these mandates unchanged. If a mandate names a task-specific route, model, field or error code, it is a script, not a factory.

## Repo layout

```
mandates/          one mandate per seat
FACTORY.md         this file
app/               the service the factory builds (task-specific)
tests/             tests the factory must pass
docker-compose.yml optional local run
```

## Room export

The BAND room export and a ≤5 minute recording of the room are part of the submission. Record the full run: job → stages → handoffs → final artifact.
