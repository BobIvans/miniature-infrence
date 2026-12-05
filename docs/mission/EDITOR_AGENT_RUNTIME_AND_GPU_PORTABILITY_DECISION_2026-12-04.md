# Agent Runtime, Browser Workbench, Persistent Control Plane and GPU Portability Decision

**Mission:** CC-MASTER-2026-12-04  
**Owner:** Miniature Mission Coordinator / Architecture Integrator  
**Status:** Architecture decision and qualification contract; runtime/editor/GPU deployment is not claimed complete.

## 1. Executive decision

Do not start by forking the whole VS Code product or replacing the existing control plane. Build the smallest working, observable system in this order:

1. Durable control plane and Agent Floor that can observe one genuine worker and restore history after compute-worker loss.
2. One real agent reads a pinned repository and returns a bounded patch; deterministic evaluation qualifies it without a second LLM.
3. Two isolated workers overlap on disjoint paths. Expand only when accepted coding goodput improves and the Agent Floor remains truthful.
4. Qualify one physical GPU/backend at a time; measure read/prefill, generated tokens and accepted coding output separately.
5. Add the full remote editor/workbench and broader provider/device ecosystem after the control/worker/storage spine is reliable.

The first usable Tab is a Mission Control UI over the canonical API, not an IDE fork. The first editor is an embedded editor in a bounded workspace service. GPU workers are disposable compute nodes; the Tab, API, event history and object store must survive their termination.

## 2. Type-2 architecture and qualification do not require a second LLM

**There is no mandatory second-LLM qualification dependency.** The evaluator is a separately permissioned process/role, not a particular model or provider.

Default qualification is deterministic and model-agnostic: schema validation, formatting/lint, typecheck, builds, targeted unit/integration tests, replay tests, security checks, changed-path/interface ownership, artifact hashes, reproducible benchmark receipts and explicit acceptance criteria. The evaluator receives an immutable clean Patch Bundle and has read-only access; the implementation worker cannot author or approve its own EvaluationReceipt.

An alternate LLM can optionally challenge assumptions, trace requirements, review code or propose counterexamples. Its absence is recorded as `LLM_REVIEW_SKIPPED_UNAVAILABLE`, not a failed build or a reason to disqualify an otherwise authorised worker. An inherently subjective criterion may remain `INCONCLUSIVE` for that dimension; implementation/research can continue, while promotion/merge/external action waits only when the TaskSpec or consequence policy genuinely requires human review.

Type-2 review is a structured engineering process, not a second-model purchase requirement:
- generate at least two viable implementation alternatives and state trade-offs;
- challenge assumptions, dependencies, data ownership, security boundaries, failure modes, recovery and cost;
- derive counterexamples and falsifiable tests;
- compare the smallest vertical slice against broader designs;
- persist sources, alternatives, assumptions, risks, tests, verdict, reviewer and short rationale.

Do not persist hidden model chain-of-thought. A concise evidence-backed architecture decision is sufficient. High-consequence security, privacy, financial, production or irreversible decisions retain explicit human approval even when deterministic checks pass.

## 3. David Ondrej's Cloudroom: useful runtime reference, not the IDE

David Ondrej's `cloudroom-core` is a self-hostable Rust runtime for coding-agent harnesses including Codex, Claude Code, Pi and OpenCode. It provides session/process/workspace management and durable session history; its published core is Apache-2.0. It is not a VS Code editor.

Reuse its *architectural ideas* as an optional harness-adapter reference: native agent-session protocols, process isolation, durable journals, recovery, diagnostics, and local/cloud session lifecycle. Do not fork or adopt the service wholesale before a pinned-SHA code/license/security audit.

Important mismatch: Cloudroom's current core documentation says its agents run without approval prompts. That is not our desired Local PC authority model. Any adapter must keep Miniature's TaskSpec, capability broker, exact-command preview, user approval, sandbox, EventStore, STOP and revoke authoritative. Cloudroom or another harness may request an action; it cannot grant itself access.

References:
- Cloudroom Core repository and Apache-2.0 notice: https://github.com/davidondrej/cloudroom-core
- Cloudroom Core setup, persistent journal/history and no-approval warning: https://github.com/davidondrej/cloudroom-core/blob/main/docs/setup.md
- Cloudroom overall architecture and harness/session portability: https://github.com/davidondrej/cloudroom

## 4. Browser IDE strategy: smallest first, full IDE only when justified

### MVP — embedded editor, not a VS Code fork

Use an embedded Monaco editor in the existing Command Center, authenticated Workspace API, file tree/search/diff, and a bounded remote terminal. The editor talks to the Workspace API; it does not talk directly to the host shell, GPU provider or agent scheduler.

Language support is capability-driven:
- LSP adapters provide diagnostics, completion, symbols and navigation where a language server is installed and qualified.
- DAP adapters provide debugging where a debugger adapter is installed and qualified.
- Per-language toolchain profiles declare compiler/interpreter, formatter, linter, test runner, version and sandbox requirements.
- A language without an installed/qualified server or toolchain is shown as unsupported/partial; it must not block other languages.

This provides an extensible language surface without copying the entire VS Code repository or pretending every language works automatically.

### Full IDE candidates — evaluate only after MVP

| Candidate | Best fit | Constraint / decision |
|---|---|---|
| Monaco + Workspace API | Smallest first browser workbench | Recommended for first Tab; add language servers and terminal adapters incrementally |
| Eclipse Theia | Modular browser/desktop IDE platform | Independently developed, frontend/backend separated, VS Code extension compatibility through a supported API subset and Open VSX; some extension APIs are incomplete. Use if a full platform is justified |
| code-server | Full VS Code-like web IDE | MIT-licensed project; wraps VS Code source through a submodule plus patches. Use if high VS Code UX/extension fidelity matters more than a minimal embedded workbench |
| OpenVSCode Server | Browser-hosted VS Code source | Direct VS Code fork; review extension marketplace, licensing, updates and exposed server surface before adopting |

Theia is a platform, not a VS Code fork. Its documentation describes the browser frontend/remote backend split and notes that some VS Code extension APIs remain stubbed. code-server documents its submodule/patch approach and MIT licence.

References:
- Theia architecture: https://theia-ide.org/docs/architecture/
- Theia extension compatibility and Open VSX: https://theia-ide.org/docs/extensions/
- Theia extension compatibility limitations: https://theia-ide.org/docs/user_install_vscode_extensions/
- code-server vs OpenVSCode Server: https://github.com/coder/code-server/blob/main/docs/FAQ.md
- code-server MIT license: https://github.com/coder/code-server/blob/main/LICENSE
- VS Code source and product license distinction: https://code.visualstudio.com/License/

Decision gate: do not select a full IDE by popularity alone. Run a small spike against our required features (workspace API, auth, terminal, diff, Python/TypeScript/Rust LSP, extension compatibility, headless workers, reconnect, CPU/RAM footprint, update/patch burden and license/SBOM).

## 5. Agent harnesses, languages and authority boundaries

Define one `AgentHarnessAdapter` contract with operations such as `start`, `health`, `events`, `checkpoint`, `resume`, `cancel` and `collect_artifacts`. Harnesses may include Codex, Claude Code, Pi, OpenCode, local models and future workers. Their native prompt/tool loop is their own implementation; Miniature owns TaskSpec, path/interface leases, workspace, budgets, capability approval, EventStore, evaluator and final state.

Support any language only through an explicit workspace profile: LSP/DAP server, compiler/interpreter, dependency manager, formatter/linter, test/build commands, sandbox and declared resource needs. An IDE extension is not a secure execution authority. All commands pass through the same bounded workspace runner and policy.

## 6. AMD/NVIDIA portability: one interface, separate qualified backends

Do not try to bypass a missing driver, unsupported operation, kernel or model architecture with a generic shim. The right design is one inference API with vendor-specific, pinned backend builds and explicit compatibility receipts:

- AMD Instinct: ROCm user space, HIP/hipcc, AITER and exact gfx target where required.
- NVIDIA: CUDA runtime, driver, compiled kernels and exact compute capability.
- CPU reference: correctness and regression baseline, not a proxy for GPU performance.

HIP/HIPIFY can port a supported subset of CUDA C++ calls and make shared-source HIP applications possible, but AMD documents that HIP is not a drop-in replacement for all CUDA libraries/APIs; unsupported features need manual implementation and hardware-specific performance tuning. Triton or another portable kernel framework may be used only when its exact backend/architecture is qualified. A common API does not mean a common binary or equal performance.

One initial run uses one physical accelerator and one serving instance. Probe the actual GPU SKU/UUID, architecture, memory, driver, ROCm/CUDA, framework and kernel set before download/launch. Build separately pinned runtime images per backend. Never silently change model, quantization, kernel or GPU.

### Current Inkling distinction

The current upstream vLLM Supported Models page (checked 2026-12-04) says Inkling 2 Small with routed MXFP8 experts is supported on ROCm for MI300/MI350 conditions, while `Inkling2LoopForConditionalGeneration` (Inkling 2 Mini) is not supported on ROCm. Therefore:

- MI300X can be qualified as an accelerator/backend with a separately named, supported platform-control workload.
- Inkling 2 Small MXFP8 can be considered a named ROCm platform-control model only after exact version/checkpoint/runtime qualification.
- Neither result is evidence that Inkling 2 Mini ran successfully on MI300X.
- Keep the Seekr FP8 Mini candidate separate and experimental until W4-05 full provenance audit and W4-03 independent reproduction pass.
- A CUDA/NVIDIA path must also be qualified for the exact Mini architecture/checkpoint; do not infer it from general CUDA support.

References:
- Current vLLM Supported Models: https://docs.vllm.ai/en/latest/models/supported_models/
- AMD HIP programming overview: https://rocm.docs.amd.com/en/docs-10.1.0/reference/hip-programming.html
- HIP CUDA porting guide: https://rocm.docs.amd.com/projects/HIP/en/latest/how-to/hip_porting_guide.html
- vLLM GPU backends: https://docs.vllm.ai/en/latest/getting_started/installation/gpu/index.html

## 7. Benchmark what is actually measured

Do not collapse different throughput measures into one headline:

1. Repository read/retrieval: files/s, bytes/s, symbols/tests recalled, recall/precision and wall time.
2. Context packing: input tokens admitted, tokenization/packing time and exact source coverage.
3. Model prefill: input/prompt tokens per second.
4. Model generation: decode/output tokens per second and end-to-end output tokens per second.
5. Agent work: accepted patches/tasks per hour, test correctness, rework, retry rate and cost per accepted task.

Use the same pinned model/checkpoint/backend/runtime and workload across GPU concurrency levels. **Separately**, the coding-goodput lane qualifies one agent read, one bounded write patch, then two overlapping workers, then 4/8 and beyond only while accepted coding goodput improves without quality, stability or cost regression. The coding sequence does not gate raw GPU throughput qualification or inference tuning. Logical agent count is not the same as simultaneous GPU decode streams.

## 8. Persist the Tab when the AMD instance is gone

The browser tab is a view, not the source of truth. Keep the control plane and durable stores outside the GPU VM:

- Postgres/EventStore: mission/task/run/lease/event/decision metadata, cursors, projection watermarks and compact indexes.
- Private S3-compatible ObjectStore (R2 first candidate or private Supabase Storage for small deployments): original imports, checkpoints, logs, patch bundles, model/benchmark artifacts and media.
- Browser IndexedDB: optional cache for fast reconnect/offline view only; never the sole copy of history or the only place a user decision exists.
- GPU server: ephemeral compute only. It must not be the only home for API, session metadata, history, source files or final artifacts.

Before shutdown: stop admissions; finish/cancel worker actions; flush durable event outbox; checkpoint; upload artifacts; verify hashes and ACL; record terminal receipt; terminate the instance; verify provider-side destruction and billing state. If a VM is killed unexpectedly, resume from the last durable checkpoint/event cursor and mark any lost in-flight work honestly.

The Command Center should continue to load the last mission state, Agent Floor, event history, patches and receipts when GPU workers are STOPPED. Do not auto-reprovision GPU just because the user reloads the Tab. GPU idle timeout, max lifetime, budget deadline and STOP must work without an LLM call.

Persistent storage, backups, network egress and hosted API may still incur costs; the objective is to stop accelerator charges when the accelerator is destroyed, not to promise zero total platform cost.


### Resume the same logical agent run on a replacement instance

Durability is stronger than restoring the browser's last page. After the AMD instance is destroyed or a provider campaign closes, Miniature restores the **same logical mission/task/run** on a new compatible compute attempt from the last verified external checkpoint.

- Persist a `ComputeCheckpointManifest` with TaskSpec hash, logical run ID, attempt/session, last committed step, EventStore cursor, fencing generation, exact model/tokenizer/renderer/quantization/loop profile, backend/runtime/container/config digests, workspace snapshot/base/head, context refs, completed tool-action idempotency IDs and verified artifact hashes.
- On replacement, verify the checkpoint and workspace hashes, keep mission/task/logical run IDs, create a new attempt/session, increment fencing, rehydrate the pinned model/runtime and resume from the last committed safe point.
- Completed external tool actions are deduplicated. In-flight non-idempotent operations are not blindly repeated; discard the incomplete generation and re-plan or request review.
- GPU memory and KV cache are not portable source-of-truth. Discard/recompute by default; restore a KV cache only when the exact backend/runtime/device profile explicitly proves compatibility.
- Same-vendor replacement is preferred. Cross-vendor resume needs a separately qualified CUDA/ROCm model-runtime profile and a new compatibility receipt; never move a ROCm binary/cache to CUDA as if interchangeable.
- Automatic re-provision is controlled by an enabled, owner-approved `ComputeFailoverPolicy` with exact allowed SKU/backend profiles, expiration, attempt count, hourly and total extra cost caps. The default is disabled. Browser reload never triggers a GPU launch; only a verified provider-termination event can trigger an already-approved failover policy.

## 9. Parallel implementation tracks (no global stage barriers)

The mission executes as concurrent workstreams with local gates. A task may start as soon as its own exact dependencies, interface/path reservations, capability grants and budget policy pass. The table is not a serial schedule.

| Parallel track | Immediate work | Local gate / evidence |
|---|---|---|
| Control plane, durability and STOP | EventStore, leases/fencing, external artifacts, worker events, host supervisor, Agent Floor and recovery | The component API, deterministic tests and process evidence for the affected operation |
| Inkling/model/backend discovery | MI300X fingerprint, Seekr source/model hashes, ROCm/HIP, CUDA and CPU backend matrix, alternative runtime audit | Exact hardware/model/runtime pins and typed compatibility verdict |
| Early GPU baseline and optimisation | First bounded Inkling 2 Mini smoke, concurrency sweep, profiling and matched optimisation loop | Durable external run receipt, supervised process-tree STOP/destroy, compatible candidate and explicit spend approval |
| Agent coding goodput | One real coding worker, deterministic evaluator, then two isolated overlapping workers and capacity scaling | TaskSpec, worktree isolation, leases/fencing, accepted patch and evaluator receipts |
| Command Center and workbench | Hosted Tab, Inspector, terminal/diff, editor/LSP, device pairing and connectors | The specific API/event/permission contract; full tab restore is qualified independently |
| Memory, consent and ecosystem | History import, retrieval, user intent reconciliation, provider policies and optional contribution features | Purpose-specific consent, provenance, ACL and feature-specific tests |

The first GPU baseline does not wait for the two-worker coding swarm or the full workbench. The one-agent/two-worker sequence remains meaningful only for accepted coding goodput. The physical GPU receives an exclusive lease for isolated measurement windows; CPU-side coding, tests, research and UI work continue in parallel. Agent-generated GPU requests are measured later in a separately labelled load profile.

For the exact run/stop/optimisation contract, see [CONTINUOUS_PARALLEL_INFERENCE_OPTIMIZATION_LOOP_2026-12-04.md](CONTINUOUS_PARALLEL_INFERENCE_OPTIMIZATION_LOOP_2026-12-04.md).

Do not start at a polished UI stage or show a visual swarm without real process evidence. Do not treat raw tokens/s as accepted coding goodput, or accepted coding goodput as a prerequisite to measuring raw tokens/s. Do not let an optional second LLM or the death of a GPU VM stop the durable Mission Control surface.
## 10. Task ownership additions

- W0-07: Type-2 architecture synthesis and implementation-ready development sequence.
- W1-16: durable Tab/history recovery after compute/GPU instance termination.
- W2-11: deterministic-first evaluation plane; optional LLM review, never a mandatory second-LLM dependency for worker continuation.
- W4-07: single-GPU ROCm/HIP, CUDA and CPU backend matrix.
- W3-02: embedded Monaco/workspace MVP with a measured gate before Theia/code-server/OpenVSCode adoption.

These are work packages and acceptance contracts, not claims that the services have already been deployed.