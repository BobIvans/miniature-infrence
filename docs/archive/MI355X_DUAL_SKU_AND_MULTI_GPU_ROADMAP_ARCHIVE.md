# Archive — MI355X, Dual-SKU and Multi-GPU Inference Roadmap

**Archive date:** 2026-11-29  
**State:** ARCHIVED / NOT ACTIVE  
**Reason:** Current execution envelope is one physical MI300X under AMD Developer Cloud's $100 MI300X-only credit. Maintaining MI355X and multi-GPU implementation tasks in the active queue would create duplicate work and distract from the funded hardware.

This archive preserves earlier strategy and task content. It is not an instruction to execute these tasks, rent hardware or allocate agents.

## Reactivation gate

Reactivate only after the owner has approved a separate hardware/budget envelope and the single-MI300X campaign has delivered its required shell, benchmark and inference artifacts. Reactivation must use a new versioned task and a fresh evidence review; do not resume stale branches or assumptions blindly.

## Parked areas

- MI355X/gfx950 TP1/TP2/TP4 deployment, kernel/graph tuning and SGLang tracker implementation.
- MI300X four-GPU TP4 and 8× node experiments.
- All cross-SKU runtime qualification as an active deliverable. Keep generic capability interfaces, but do not implement gfx950 code now.
- Multi-GPU Tensor Parallelism, Expert Parallelism, Data Parallelism, DeepEP and RCCL/collective tuning.
- Prefill/decode disaggregation between GPUs or nodes.
- CXL, RDMA, remote DRAM/HBM, MoRI, Mooncake multi-node KV and other remote-memory tiers.
- NVMe active-KV hierarchy and remote cache deployments.
- ATOM, TileRT and SGLang comparative serving campaigns until a single runtime baseline is qualified.
- MI355X-only mono decode, wide assembly decode, gfx950 AITER/CK/Triton and breakable-graph work.
- Broad kernel backport activity driven by gfx950 tracker PRs without gfx942 evidence.

## Historical source files retained

The following files are historical design artifacts and must be treated as ARCHIVED:
- docs/strategy/DEEPSEEK_V4_1_FLASH_1017_MI355X_OPTIMIZATION_PLAN.md
- docs/strategy/DUAL_SKU_MI300X_MI355X_PORTABILITY.md
- docs/roadmap/DUAL_SKU_1017_DEPLOYMENT_PROFILES.json
- docs/roadmap/DEEPSEEK_1017_DUAL_SKU_RESEARCH_ASSIGNMENTS.json
- docs/roadmap/TASK_003_DUAL_SKU_INFERENCE_FACTORY_IMPLEMENTATION.md
- docs/archive/WORK_PACKAGE_BACKLOG_DUAL_SKU_ARCHIVE.json

## What stays useful in active scope

- Hardware capability detection as a portable interface, initially implemented only for gfx942.
- Exact model/checkpoint provenance rules.
- Quality-first benchmark contract and separation of committed output from input/cache/speculation.
- One source-of-truth task ledger, one integration writer, independent evaluator and bounded agent orchestration.
- Pinned dependencies, minimal upstream reuse, licence/provenance checks, rollback and experiment receipts.
- The principle that one codebase may support future SKUs through versioned profiles. Future compatibility is a design constraint, not current GPU work.

## No deletion

Do not delete the historical source files as part of this archive. Add an archive banner/pointer and remove them from the active "Read this first" path. This avoids losing research while preventing agents from executing stale multi-GPU work.
