# Reusable Code Primitive Registry

Status: target architecture and research adaptation. No external primitive catalogue is automatically trusted or imported.

## 1. Why a primitive registry is different from repository RAG

A code graph explains where code lives and how it relates. A repository skill explains how to use a codebase or tool. A code primitive is a reusable, executable building block whose interface, dependencies, tests, provenance and permissions are known.

For example, a flashloan callback guard, a typed DEX quote adapter, a deterministic benchmark receipt validator or a generic event-replay harness may become a primitive after it has a stable contract and reproducible tests.

The registry should reduce repeated rediscovery and glue-code generation. It must not become a second source of truth for Studious Pancake strategy owners or a source of unreviewed copied code.

## 2. Primitive manifest

Every candidate primitive has a versioned manifest:

| Field | Required content |
|---|---|
| primitive_id / version | Stable name and immutable release |
| purpose / applicability | What it does and what it must not be used for |
| interface | Typed input/output schema and error semantics |
| dependencies | Complete dependency closure, version and license |
| provenance | Original repository, commit, file/source references and author |
| integrity | Content hashes, SBOM, build/test receipt and optional signature |
| compatibility | Language, runtime, operating system, model/tool and ABI versions |
| permissions | Filesystem, network, secrets and external capabilities required |
| tests | Unit, integration, negative, regression, property and replay cases |
| evidence | Evaluator result, known limitations and supported workload classes |
| maintainer | Responsible owner, update policy and rollback target |

Unknown license, missing dependency closure, unsupported runtime or unexplained permission requirements keep a primitive quarantined.

## 3. Lifecycle

~~~text
DISCOVER
   |
   v
SOURCE / LICENSE / SECURITY REVIEW
   |
   v
EXTRACT INTERFACE + DEPENDENCY CLOSURE
   |
   v
BUILD TEST / PROVENANCE RECEIPT
   |
   v
QUARANTINED CANDIDATE
   |
   v
TARGET-REPO ADAPTATION IN SANDBOX
   |
   v
CONTRACT + REGRESSION + INDEPENDENT EVALUATION
   |
   v
ACTIVE VERSION  <---->  DORMANT / QUARANTINED / REVOKED
~~~

Promotion applies to an exact version and compatibility scope. A new upstream release is a new candidate until its changes and dependency closure are re-evaluated. Never silently float to a new tag or branch head.

## 4. Search and activation to save tokens

Use progressive disclosure:
1. Search a small catalogue index by task, capability, language and dependency constraints.
2. Return only the primitive manifest, applicability and evidence summary.
3. Fetch interface definitions and dependency graph for selected candidates.
4. Fetch code only for a candidate that is actually being adapted or tested.
5. Pass source and artifact references to workers rather than copying the whole component into every prompt.

The agent may propose an alternative primitive, but the deterministic resolver checks its contract, licence, compatibility, security and cost before dispatch.

## 5. Adaptation, not blind vendoring

A retrieved component is not automatically correct for the target repository. Adaptation must:
- map source interfaces to target contracts;
- identify incompatible assumptions and version differences;
- preserve target repository conventions and canonical owners;
- resolve dependency conflicts;
- run tests from a clean sandbox;
- retain source attribution and a patch explaining changes.

Prefer calling a pinned upstream library behind a narrow adapter when its API and maintenance are suitable. Copy source only when license permits, its dependency closure is understood and there is a maintenance owner.

## 6. Relationship to Studious Pancake

The current Studious graph remains authoritative for code structure, source ranges, history and test impact. The primitive catalogue is a separate index of reusable, tested capabilities. It may link to Studious symbols and source receipts, but must not duplicate the graph or redefine strategy, evidence, market-data or execution owners.

For DeFi primitives, add invariant, fork/replay and adversarial tests. A primitive with a successful unit test but no protocol/economic qualification remains experimental.

## 7. Research references and limits

- The LEGO / CodeFace paper is a research blueprint for agent-native components with interfaces, dependency closures, tests and provenance. Its reported gains are paper results, not a promise for this factory.
- repo-to-skill tools are useful for converting a repository's workflow into a portable agent skill, but their output is an instruction layer, not a proof that code is safe or executable.
- The reviewed r2s implementation declares Python-first tracing and lower structural confidence for other languages; its own evaluation marks missing evidence as skipped rather than pass. Treat it as a candidate extractor and preserve confidence metadata.
- Graphlore offers token-budgeted graph retrieval and a 14-language extractor, but its own README claims are not a benchmark on Studious Pancake. It is an alternative to compare behind the existing graph interface, not a second canonical graph.

## 8. Required metrics

Measure primitive reuse rate, adaptation effort, tokens and GPU time saved, build/test pass rate, regression rate, dependency/license failures, accepted-task lift and maintenance cost. If a primitive takes more time to adapt or creates more regressions than a fresh implementation, quarantine it.