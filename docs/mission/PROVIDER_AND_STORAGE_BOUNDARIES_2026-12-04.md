# Provider and Storage Boundaries — AMD, NVIDIA, Supabase and Library

## Decision summary

Use four distinct service domains behind one Control Center:

1. Compute: AMD and NVIDIA are separate GPU-node providers.
2. Inference: model-serving endpoints expose a common request contract but retain vendor/model-specific deployment profiles.
3. Library: source originals and English-normalized context are managed by the existing canonical Library owner, determined by code/DB audit.
4. Cloud data services: Supabase can provide optional auth, sync, structured metadata, derived vectors and selected object storage. It must not become a second task scheduler or silently replace the existing local Library.

"Laya" is currently an internal/legacy namespace visible in Miniature's existing Laya Desk code. Do not use it as the public product name unless the user confirms that choice. It may be used as a code module identifier where existing code requires it.

## Compute provider abstraction

The interface should register provider capabilities rather than expose vendor-specific commands to the browser.

A node capability record includes GPU vendor/SKU/architecture, device count, HBM/VRAM, runtime/driver, container digest, model revision support, precision, context, concurrency, observed output rate, latency, health, cost and attestation evidence.

AMD adapter:
- ROCm ecosystem; current Miniature active route is vLLM + AITER on one physical MI300X.
- Preserve current credit scope and full-model qualification blockers.
- No unapproved launch/upgrade/spend.

NVIDIA adapter:
- CUDA ecosystem.
- Candidate runtimes depend on exact model and platform: vLLM, Triton Inference Server or NVIDIA NIM.
- Triton exposes inference queue/compute/latency and GPU metrics; use the actual exporter interface and label metric source.
- NVIDIA GPU Operator is a Kubernetes infrastructure lifecycle component; NIM Operator orchestrates NIM deployments and requires a qualifying cluster/runtime and appropriate access. Neither is required for the first single-machine browser MVP.
- NIM container/model access may require NVIDIA Developer Program/AI Enterprise subscription or NGC credentials. Do not assume it is free.
- No CUDA driver installation, GPU reset, overclock, firmware change or cluster provisioning from the browser MVP.

Do not assume one model build, quantization or runtime works identically on ROCm and CUDA. Keep exact model/runtime/driver/container compatibility receipts per node.

## Common inference gateway

The control plane can expose a provider-neutral gateway for model calls. The request contract should include model alias, resolved provider/model revision, task class, token budget, context budget, timeout, cancellation, response mode, tool schema, cache key and audit trace ID.

The gateway routes to a specific qualified node/endpoint. It must record provider, model, input/cache/output counters, latency, cost or UNPRICED and evidence status.

Common gateway does not mean common GPU memory, shared VRAM or cross-vendor batch. Different GPU vendors are separate serving nodes and may require different model profiles.

## Supabase role

Supabase is appropriate for optional cloud capabilities:

- Auth: user/account identity and app session.
- Postgres: normalized source/message/topic/idea metadata, sync cursors, access policy metadata and references to object hashes.
- pgvector: derived embeddings, with model and version metadata.
- Storage: selected encrypted source objects/artifacts if storage policy and cost fit.
- Realtime: notify browser sessions of metadata/agent status projection updates.
- Edge Functions: optional bounded server-side integration only when there is a measured need.

Supabase is NOT:
- the GPU inference runtime;
- a replacement for the task/lease/event scheduler;
- a guaranteed multi-terabyte archive solution without cost/limits analysis;
- an authorization bypass for Google data;
- a place to put provider secrets in frontend variables.

Initial path should remain local-first. Build interfaces and deterministic local tests first. Connect a real Supabase project only after the owner chooses the project/region/data residency, backup/retention, expected bytes, RLS policy and authorized cloud-use scope.

Current changelog requires attention: new public-schema tables are not exposed through Data API automatically under the 2026-10-30 rollout. Explicit grants and RLS are separate checks. Test both. Never expose a service-role key. Do not use user-editable user_metadata for authorization. Google login in Supabase does not itself grant Drive/Gmail content scopes; provider data authorization is a separate OAuth flow.

## Laya / Library naming and storage

Keep existing Laya Desk implementation as a code-level name where it already exists. The new platform brand stays undecided.

The canonical Library owner must be proven by audit because current repos contain related but distinct local storage/context implementations:
- Miniature Knowledge Studio / existing context store references;
- Scaling Chrome Extensions content.sqlite3 / SQLite+FTS local source library;
- Studious Pancake RepoIntel and evidence snapshots.

Do not create a fourth Library. Select one canonical original/source store and connect the other repos through versioned APIs and source/content hashes.

English-first projections:
- canonical English title, abstract, tags, aliases and schema values;
- original source text/media stored unchanged with language and provenance;
- translation is a derived versioned artifact;
- every topic/idea has exact links to source-message occurrences;
- deduplication creates alias/identity relations, never deletes original messages or distinct functions.

## Storage tiering

- Hot: in-memory task/runtime projections, active inference cache, temporary UI state.
- Warm: local SQLite/Postgres metadata, FTS indexes, recent artifacts and reusable context packs.
- Cold: compressed content-addressed originals, voice/video blobs, screenshots and old traces in durable object storage.
- Derived: embeddings, summaries and translations; rebuildable from original sources.

Only hash references and selected context ranges are sent to agents. Full archives are never copied into each worker prompt.

Large binary data is stored once. Deduplication must preserve separate source occurrences and access rights even when bytes are identical.

## Initial decision

Before a real Supabase project is connected, deliver a local storage adapter contract and owner map. Before a second GPU provider is connected, deliver the node capability contract and a model/GPU compatibility receipt. Before the hosted web app can operate the PC, deliver the authenticated Local Runtime pairing contract.

A browser-only control page with no worker events, no local runtime and no evaluator is not an implemented command center.
