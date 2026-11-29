# Hermetic Task Testing and CI Replay

Status: implementation contract for isolated agent workers and independent evaluators.

## 1. Why task sandboxes matter

A passing test in a worker's mutable environment is not enough. Parallel agents can contaminate shared caches, generated files, environment variables, test fixtures or dependencies. The evaluator must be able to reproduce the candidate from a clean, pinned state.

## 2. Per-task execution environment

Each worker/evaluator environment should have:
- immutable container image digest and dependency lock;
- exact repository base SHA and ChangeIntent;
- separate worktree and scoped writable paths;
- non-privileged user and resource/time limits;
- allowlisted network egress;
- no host home directory, wallet file or unrelated cloud secret mount;
- separate build/test cache namespace unless cache content is verified and safely shared;
- deterministic clock/random/network fixtures where relevant;
- immutable test/evidence artifacts with hashes.

Protected evaluation cases must be stored outside the implementation workspace. The evaluator runs the candidate from a clean checkout and verifies the actual patch SHA.

## 3. Local CI replay

nektos/act can execute supported GitHub Actions workflows locally through Docker containers, giving faster feedback while editing workflows and actions.

Use it for:
- quick local feedback on workflow changes;
- repeated checks before opening/updating a PR;
- debugging supported job/step behavior;
- a reproducible local task runner where workflows are already the canonical definition.

But act uses local Docker images and is not guaranteed to match every GitHub-hosted runner, service, permission or network condition. Keep real GitHub Actions as the canonical PR/merge CI. Record known emulation gaps.

## 4. Artifact and plugin supply chain

Before running or promoting a skill, primitive, plugin, action or generated script:
- verify source origin, commit and license;
- resolve and pin dependency closure;
- generate/check SBOM and content hashes;
- scan for secrets and known vulnerabilities;
- inspect requested filesystem/network/credential permissions;
- use signature or trusted provenance attestations when available;
- run in a disposable sandbox;
- preserve test and evaluator receipts;
- retain a rollback and revocation path.

A package manifest describes capability; it does not prove that the package is safe. Agent-generated plugins are untrusted until reviewed and tested.

## 5. Reproducible candidate gate

The integration service should require:
1. clean checkout at pinned base;
2. candidate diff matches admitted ChangeIntent;
3. exact build image and dependencies available;
4. protected tests and static checks run;
5. evaluator-owned cases pass;
6. artifact hashes and CI receipts match the candidate SHA;
7. integration/merge authority approves.

If local CI passes but hosted CI fails, quarantine the patch and investigate the environment difference. Never silently downgrade the gate.