# Distributed AI Compute Exchange and Multi-Resource Scheduling

**Mission:** CC-MASTER-2026-12-04  
**Owner:** Miniature Inference Factory and canonical Mission Scheduler  
**Status:** future architecture and implementation contract; no public resource pool, node agent, marketplace or distributed inference cluster is deployed.  
**Language:** repository and agent contracts in English; user-facing collaboration in Russian.

## 1. Product decision

Build one browser Command Center that combines repository/function intelligence, coding agents, model routing and an optional distributed compute exchange. A user can inspect code, assign agents, follow real task/run events, see the resource pool, contribute selected hardware, pause/revoke contributions and inspect metering or earned credits.

The exchange is a **multi-resource scheduler**, not a claim that unrelated PCs become one giant shared computer. Every physical node remains an independent failure, trust, latency and resource boundary. Pool totals are inventory and scheduling capacity summaries; actual admission reserves resources against a specific node/device and lease generation.

The core service remains usable when every contribution is OFF. A contributor chooses resources, schedule, workload types, caps, owner priority, network policy, compensation mode and expiry independently.

## 2. What a PC can contribute

The node capability inventory must distinguish:

| Resource dimension | What it can serve | Placement semantics |
|---|---|---|
| CPU cores / CPU time / SIMD | Parsing, Tree-sitter, SCIP support tasks, builds, tests, deterministic transforms, embeddings/ASR where efficient | Independent per-node workers |
| Host RAM capacity | Worker heaps, model loading, document/code batches, local cache and KV-cache offload | Node-local reservations; not one cross-PC address space |
| RAM bandwidth / NUMA topology | Memory-bound CPU work, local inference support, parsing and embedding throughput | Node-local performance constraint |
| GPU model / architecture / compute | Local LLM inference, embeddings, reranking, image/video/ASR batches, compilation accelerators | Compatible GPU cohorts or independent replicas |
| GPU VRAM / HBM | Model weights, activations and KV cache for a particular GPU workload | Device-local capacity unless a qualified high-speed multi-GPU fabric exists |
| NPU / integrated GPU | Small private models, local classification, voice preprocessing, embeddings and media acceleration where supported | Device/runtime-specific capability |
| Video encode/decode engines | Remote IDE streaming, authorised video transcode and media preprocessing | Node-local codec sessions |
| NVMe / SSD capacity and IOPS | Model cache, build cache, temporary chunks, checkpoints and encrypted replicas | Node-local cache/storage offers; never sole canonical archive |
| Network ingress/egress, RTT, jitter, loss | Artifact transport, model downloads, remote task results, streaming and inference routing | Measured path quality and explicit egress policy |
| Power / thermal headroom / battery | Predictable availability and safe workload limits | Owner caps, thermal shedding, plugged-in/idle schedules |
| Uptime / availability window | Batch jobs, long-running inference replicas and deadline selection | Best-effort, scheduled or reserved service class |

Do not collect public IP addresses, browsing history, keystrokes or unrelated personal device activity as a substitute for resource telemetry. A coarse region/latency class is usually sufficient for routing.

## 3. Five distinct memory and capacity tiers

Never add these into a fictional interchangeable RAM number:

1. **HOST_RAM:** physical RAM on one node. Reserve it for that node's process and worker.
2. **GPU_HBM / GPU_VRAM:** memory attached to a specific accelerator. It has separate runtime, architecture and capacity constraints.
3. **LOCAL_KV_CACHE:** model KV blocks held in the same node's GPU or CPU RAM. This can reduce prefill work or relieve VRAM pressure when the serving engine supports it.
4. **REMOTE_CACHE / OBJECT_STORE:** network-addressed cache/checkpoint/artifact objects. Useful for reuse and spill, but network transfer and serialization latency apply.
5. **DISTRIBUTED_WORKING_SET:** multiple independent workers each using their own local RAM while sharing immutable input/output objects. This is the default way to benefit from aggregate RAM capacity.

A pool dashboard may show, for example, the sum of available host RAM across 500 nodes. That number means the pool can place many independent node-local workloads; it does not mean one process can allocate a 500-node shared heap.

Ray Serve LLM documents vLLM KV-cache offloading to CPU memory or local disk, and optional distributed storage backends. Treat remote KV transfer as a separately benchmarked cache tier, not as zero-latency RAM. Cross-node tensor/pipeline parallelism is a qualified low-latency cluster capability, not the default for residential WAN nodes.

## 4. How the pool produces coding work and inference tokens

The system must distinguish logical agents from actual compute and model streams:

- **Logical agent/task:** a durable task state, owner, context capsule, budget and next action. Hundreds or thousands can be queued without a process running for each.
- **Tool worker:** an isolated process/workspace that reads code, runs tools and creates a patch.
- **Model request:** a request admitted to one compatible model/provider route.
- **Decode stream:** a live generation stream consuming a specific model-serving replica's capacity.
- **Evaluator slot:** independent CPU/runtime capacity used to test a patch.
- **Integration slot:** serialized capacity for the single canonical writer.

A coding workflow creates many independent jobs: parse changed files, index symbols, find callers, update tests, build packages, run linters, execute deterministic test suites, produce embeddings, compare patches and prepare review bundles. These can be distributed across CPUs and GPUs without pretending they share memory. One integration writer applies accepted Patch Bundles to the parent PR in a serialized order.

LLM tokens are produced only when a model performs inference. A contributed GPU may host a qualified model replica and serve authorised requests, or run independent batch inference. The token meter records input, output, cached input, active generation time, model/runtime revision, hardware, route, retries and accepted outcome. A hardware pool is not itself a supply of transferable ChatGPT/Gemini subscription tokens.

For consumer PCs, prefer **model replication + whole-request routing**: load a compatible model on one node, then route a complete request to that replica. This tolerates independent nodes and avoids moving every token across the WAN. Send one model across several GPUs/nodes with tensor or pipeline parallelism only when the hardware/runtime/model are compatible and the measured interconnect has sufficient bandwidth and latency.

## 5. Placement and admission

The scheduler selects a node using hard capability gates and an explainable score:

- task class and required runtime/model/quantization;
- CPU architecture, instruction set, core count and measured performance;
- free host RAM and required RAM bandwidth/NUMA placement;
- GPU vendor, architecture, VRAM, driver, runtime, framework and exact model qualification;
- disk capacity/IOPS and available cache;
- measured upload/download bandwidth, RTT, jitter, packet loss and network policy;
- node heartbeat freshness, current load, thermals, power and owner availability schedule;
- source-data privacy tier, data locality, region constraints and consent;
- deadline, cost/credits, tenant fairness, queue age and expected accepted-task goodput.

Admission reserves a **resource vector on one node** for each worker assignment. Resource dimensions have explicit quantity and unit (for example 4 CPU cores, 12 GiB HOST_RAM, 8 GiB GPU_VRAM, 40% GPU compute, 100 GiB DISK, 20 MiB/s network egress). Never overload a byte-only reservation schema to represent CPU cores, GPU percentages, network bandwidth or power.

Use one authoritative Mission/EventStore/task DAG/lease authority. Resource catalogues and pool snapshots are rebuildable projections. Every reservation binds task, run, worker, node fingerprint, accepted offer, consent, expiry and fencing token. Atomic reservation and task claim prevent concurrent workers from overcommitting the same physical capacity.

Fairness should be per tenant/project and resource family, with quotas, borrowing limits, queue-age protection, backpressure and reserved capacity for STOP/recovery/evaluation/integration. Kubernetes Kueue is a useful reference for quota reservation, admission checks, topology-aware capacity and fair sharing; it is not automatically the required runtime for unmanaged residential nodes.

## 6. Node agent and contributor controls

A future Miniature Node Agent must:

- be separately installed and paired by the computer owner;
- use authenticated outbound TLS and signed/versioned updates;
- publish a short-lived capability snapshot and heartbeat;
- default to no contribution until the owner creates an explicit offer;
- enforce per-resource caps, schedule, local reserve, owner priority and thermal/battery policy;
- run each job in a separate non-admin sandbox or microVM/WASM runtime with CPU/RAM/GPU/disk/time/output limits;
- provide no host filesystem, browser profile, cookies, SSH keys, password store, private LAN or secret-store access to a contributed job;
- default to no network egress; allow only task-declared destinations/protocols;
- expose a persistent visible active state, usage history, pause, revoke and STOP;
- checkpoint outputs before node shutdown and allow the owner to interrupt at any time.

The scheduler must expect nodes to disappear, reboot, overheat, lose internet or be reclaimed by the owner. Use idempotent workloads, checkpoints, expiring leases, fenced result submission and retry policies. Do not send sensitive/private source content to a third-party contributed node unless the user/data owner has authorised that data-processing location and purpose. A sandbox limits damage; it does not prove that plaintext input held in a worker's memory is invisible to the machine owner.

## 7. Integrity, quality and compensation

A resource marketplace must not pay purely on a provider's self-reported GPU seconds or token count. The owner-controlled agent reports signed metering receipts, but the platform also needs calibration benchmarks, runtime/hardware fingerprints, task hashes, result validation, random challenge jobs and redundant execution for high-value or non-deterministic tasks.

Track separately:
- accepted CPU/GPU compute time and calibrated benchmark units;
- peak/resident RAM, VRAM, storage, IOPS and bytes transferred;
- input/output tokens and active decode time;
- completed/accepted tasks, failed work, retries and verification method;
- node uptime, queue delay, latency, thermal throttling and disconnect/recovery;
- energy estimate where measurable, actual payout/credits and settlement corrections.

The exchange may support voluntary donation, free-to-requester quotas, internal credits or later cash/revenue share. These are different economic modes. Do not describe compute as costless: electricity, hardware depreciation, cooling, bandwidth, payment processing, support and fraud prevention remain real costs. No guaranteed income or payout is promised until a separately reviewed settlement product exists.

Residential network egress is a particularly sensitive capability. It is not a general residential proxy product. Keep it OFF by default, purpose-specific, destination-allowlisted, metered and revocable; do not accept arbitrary third-party traffic.

## 8. Security and trust lessons

Volunteer nodes and their results are not trusted by default. BOINC's security guidance documents result falsification, credit falsification, malicious workload distribution, storage exhaustion and participant-account compromise as relevant threat classes. Miniature must add signed workload images, independent job validation, tenant isolation, quotas, malware/dependency scanning, rate limits, secure update channels, secret isolation and incident response.

Treat model outputs, repositories, comments, websites, transcripts and imported files as untrusted data. Prompt injection must not change task scope, grant permissions or choose a destination. The host enforces tools, network and filesystem boundaries independently of the model.

Optional contribution purposes remain separate and default OFF: CPU, GPU, RAM, storage, network egress, beta inference, model training and media capture. A single platform agreement may explain the programme but cannot silently grant every optional purpose. Consent can be withdrawn; future admission must stop immediately and derivative/data lineage workflows must run where applicable.

## 9. Product surfaces in the one-tab Command Center

- **Code / Repository:** repository graph, function explorer, syntax/semantic navigation, diffs, tests, Patch Bundles.
- **Agents:** logical mission queue, real workers, sessions, dependencies, live events, pause/STOP and evaluation.
- **Inference:** provider/model registry, active replicas, queue, prefill/decode, token usage, KV-cache hit/offload, cost and benchmark receipts.
- **Compute Pool:** online nodes, CPU, host RAM, GPU/VRAM, NPU, storage, network, power/thermal and resource compatibility.
- **Node Inspector:** capability fingerprint, last heartbeat, reservations, workload permissions, runtime, usage and owner controls.
- **Contribution Market:** available offers, caps, schedule, allowed workload classes, compensation mode, pause/revoke and settlement history.
- **Function Factory:** functions/skills and their source, owner, requirements, dependencies, task graph, test receipts, usage and next recommended work.

Every status in these panels comes from the canonical event/read model and actual node/runtime evidence. No simulated agent, GPU, RAM or token meter is presented as live.

## 10. Progressive qualification gates

1. **Single owned node:** local node agent, capability schema, heartbeat, visible controls and sandboxed CPU job.
2. **One GPU node:** exact AMD or NVIDIA runtime/model fingerprint, correctness tests, measured tokens/s, thermal/power/VRAM counters and result receipt.
3. **Two independent nodes:** separate CPU/GPU/RAM reservations, node loss, stale heartbeat, owner revoke, result verification and restart recovery.
4. **Small heterogeneous pool:** 4/8/16 nodes, different CPU/GPU families, network/latency aware placement, quotas and fair share.
5. **Inference replicas:** same qualified model on independent compatible nodes, whole-request routing, batching, health checks, circuit breakers and cost/quality comparison.
6. **Distributed cache/storage:** encrypted, tenant-scoped, reconstructible cache/replicas with retrieval verification; never the sole copy of original user data.
7. **Large logical-agent campaign:** 100, 1,000 and larger queued task/agent records with lazy admission. Increase actual active workers only when node capacity, model throughput, evaluator capacity, integration capacity, error rate and accepted goodput justify it.

One thousand logical agents is a scheduler-scale target; one thousand simultaneously executing processes or decoding streams is a separate hardware and operational qualification. Never equate the two.

## 11. Candidate implementation components and references

Reuse rather than create competing control planes:

- **Miniature:** canonical mission/task/event/lease ledger, worker supervisor, inference registry/router, resource admission, Node Agent API and Command Center.
- **Studious RepoIntel:** canonical repository graph producer, Tree-sitter/SCIP indexing and SHA-bound graph capsules.
- **Existing source Library owner:** original-source archive/import and capture adapters through versioned contracts.

Technology references to evaluate with reproducible benchmarks (not mandatory dependencies):

- Ray Serve LLM: multi-node/multi-model serving, autoscaling, tensor/pipeline/data parallelism, vLLM/SGLang backends and request routing: https://docs.ray.io/en/latest/serve/llm/index.html
- vLLM/Ray KV-cache offloading and routing concepts: https://docs.ray.io/en/latest/serve/llm/user-guides/kv-cache-offloading.html and https://docs.ray.io/en/latest/serve/llm/user-guides/kv-aware-routing.html
- Kubernetes Kueue: quota reservation, admission and fair sharing patterns: https://kueue.sigs.k8s.io/docs/concepts/
- Golem Network: provider/requestor model for voluntary resource exchange: https://docs.golem.network/docs/providers
- BOINC security lessons for volunteer computing: https://github.com/BOINC/boinc/wiki/Security-in-volunteer-computing
- GDPR Article 7: demonstrable consent, purpose separation and withdrawal: https://eur-lex.europa.eu/eli/reg/2016/679/

Before public launch, review applicable EU/Latvia privacy, consumer, tax, employment, energy, telecommunications, cyber-security and payment requirements. This document is an engineering contract, not legal advice or a launch approval.

## 12. Implementation task ownership

The machine-readable assignments live in `AGENT_WAVE_LAUNCH_MANIFEST_2026-12-04.json`:

- W6-07: Node Agent and hardware capability registry.
- W6-08: resource-vector admission, pool snapshots and fair-share scheduler.
- W6-09: distributed inference replicas, KV-cache and memory tiers.
- W6-10: scale qualification for 1,000+ logical agents and capacity-aware active workers.
- W6-11: voluntary distributed storage/cache with encryption, retrieval verification and durability controls.
- Existing W2-13/W2-14, W4-01 and W6-05 remain the canonical RAM reservation, hierarchical scheduler, inference router and contributor offer owners.

These tasks are planned, not implemented. They depend on the earlier security, consent, durable ledger and worker qualification gates.


## 13. Capability trust levels and typed offer contract

Hardware inventory and owner offers are separate records. A contributor offer is validated against `schemas/resource_contribution_offer_v2.schema.json`, with explicit resource quantity/unit, schedule, per-day network ingress/egress caps, allowed destinations, owner controls and compensation mode. The permissive v1 schema is retained for compatibility only; new offers use strict v2.

Node capability trust levels are distinct:
- `SELF_REPORTED`: agent reports device specifications; suitable only for low-risk discovery and preflight.
- `BENCHMARKED`: benchmark receipt confirms observed performance for a pinned workload/runtime.
- `DEVICE_ATTESTED`: a supported TPM/TEE/secure-boot attestation flow confirms a specified device/runtime measurement. This is optional and is never assumed to exist on every PC.
- `QUARANTINED`: the node or evidence is stale, inconsistent, compromised or under investigation.

None of these labels alone grants access to private source data. Source ACL, purpose consent, job sandbox, destination allowlist and task sensitivity determine what may run on a node. A benchmark can establish performance, not confidentiality or trustworthiness of a machine owner.
