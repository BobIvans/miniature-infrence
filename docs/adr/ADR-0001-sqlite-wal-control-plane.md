# ADR-0001: SQLite WAL + content-addressed local artifacts as the initial durable control-plane store

- Status: ACCEPTED (local/mock scope)
- Date: 2026-11-30
- Context: Task 001 requires a durable task/decision ledger with transactional
  events, leases, fencing, idempotency and restart recovery. Candidate stores
  included PostgreSQL, Redis Streams, NATS/JetStream and Temporal.

## Decision

Use a single local SQLite database in WAL mode with `synchronous=FULL` as the
append-only event/decision ledger, plus content-addressed artifact blobs in the
same store (id = `art-<sha256[:32]>`). All task/lease state is rebuildable from
the event log (`EventStore.rebuild_from_events`).

## Rationale

- The current assignment authorizes local code changes and CPU/mock tests only;
  every distributed candidate (NATS, Redis, PostgreSQL, Temporal) violates
  AGENTS.md's dependency rule until "a concrete requirement and benchmark
  justify it" — none exists yet.
- SQLite WAL gives the required properties for one writer + N readers:
  transactional append, unique idempotency keys, monotonic fencing tokens per
  task, and crash-safe recovery on the same machine.
- Content addressing makes evidence immutable and verifiable without extra
  infrastructure; duplicate artifacts dedupe by hash.

## Consequences

- Single-host scope: no multi-node durability. Scaling out later requires a new
  ADR and a migration behind the `EventStore` interface, not a rewrite of the
  control plane.
- The ledger is a protected component (`src/inference_factory/ledger/`):
  workers cannot edit it; integration admission denies writes into it.
- Traces (observability) are correlated via trace ids but never replace the
  ledger as the source of truth.

## Alternatives rejected (for now)

- Temporal/PostgreSQL/Redis/NATS: external services; unjustified dependency
  and operational cost at this scope.
- Plain files + locks: no transactional multi-table semantics, weaker fencing.
