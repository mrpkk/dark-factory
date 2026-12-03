# Dark Factory — BAND multi-agent factory

Submission for the [Dark Factory Hackathon](https://starfieldlabs.ai/ai-hackathons/dark-factory-hackathon) (Starfield Labs + BAND), 14–21 Dec 2026.

Four coding-agent seats in BAND — **Planner, Builder, Verifier, Shipper** — that plan a job, implement it, verify it from a clean checkout, and ship a service that runs in an offline container. The human posts the job and accepts the result; the agents do the rest.

## Seats and mandates

| Seat | Mandate |
|---|---|
| Planner | [`mandates/planner.md`](mandates/planner.md) |
| Builder | [`mandates/builder.md`](mandates/builder.md) |
| Verifier | [`mandates/verifier.md`](mandates/verifier.md) |
| Shipper | [`mandates/shipper.md`](mandates/shipper.md) |

Mandates are **generic**: ownership, handoff and refusal rules only. No endpoint paths, field names, model names or error codes tied to a task.

## Flow

```
human job → Planner (PLAN <stage>) → Builder (BUILD <stage>)
          → Verifier (VERIFY PASS|FAIL) → Shipper (SHIP <stage>) → human
```

Every handoff includes a commit/diff, the exact test command, and the output. A failed verification goes back to Builder; nothing ships without a PASS.

## Architecture

See [`FACTORY.md`](FACTORY.md) for the full description, evidence trail and the offline-proof requirement.

## Offline proof

The shipped service must start from a clean container with no outbound network:

```bash
docker build -t dark-factory-app .
docker run --rm --network none dark-factory-app
```

## Status

Practice run in progress: the four seats are live in a BAND room, running on OpenCode. The hackathon task is revealed ~2 days before the 14 Dec kick-off.

## Reuse

The mandates are designed to be reusable by any team building a different service. If a mandate needs editing for a specific task, it is not generic enough.
