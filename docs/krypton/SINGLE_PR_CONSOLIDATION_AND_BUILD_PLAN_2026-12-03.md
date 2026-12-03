# Krypton / Miniature Inference — Single-PR Consolidation & Build Plan

**Date:** 2026-12-03  
**Status:** Draft documentation only. No runtime code, no merges, no spend, no GPU jobs, no wallet actions.

## Goal

Collapse the current stack of open Draft PRs into **one coherent ownership + implementation contract** so work can proceed inside a single PR (or a very short sequential chain) instead of a deep stack of parallel documentation branches.

## Active Draft PRs retrieved (Miniature Inference)

| # | Title | Type | Parent / Base | Notes |
|---|-------|------|---------------|-------|
| 72 | feat(laya): Windows PC capture + local Whisper STT | Feat (code) | #32 / feat/laya-chrome-agent-workbench | One-shot capture, loopback STT, tests present but not claimed run |
| 71 | docs(krypton): unify AI agent swarm, Compute OS, Web3 hub | Docs | #38 | Closest existing unification attempt |
| 70 | feat(krypton): consent-first Chrome history + selected media import | Docs/spec | #32 | Personal data import package |
| 69 | docs(krypton): EU AI startup competition & funding readiness | Docs | #65 | EIC 2027 tracker, evidence checklist |
| 68 | docs(krypton): glasses & watch voice-vision agents | Docs | #20 | Wearables extension |
| 67 | docs(krypton): AI music + TikTok creator pipeline | Docs | #32 | Creator vertical |
| 66 | docs(krypton): consent-first 24×7 session capture & memory | Docs | #32 | Continuous capture (opt-in) |
| 65 | docs(krypton): Riga/EU compute, CUDA/ROCm OS, X launch | Docs | #64 | EuroHPC/LUMI, AIFA-LAT |
| 64 | docs(krypton): capital, CUDA/ROCm, long-run compute governance | Docs | (umbrella) | Policy / enforcement layer |

Additional lower-numbered open drafts (Laya #32, Memory #25, wearables #20, capital, etc.) form the dependency base.

## Cross-repo (Studious Pancake) relevant Drafts

- **#723** — SHA-bound RepoIntel context capsule exporter (producer side). Blocked on dependency-contract CI until fixed.
- **#724** — Master aggregation / Japan-first finance & capital roadmap (docs).
- **#720–#722** — Voice-to-task intake, two-repo runbook, industrial handoff boundary.

**Rule (unchanged):** Studious remains the read-only graph / RepoIntel / research producer. Miniature is the control plane, Task DAG, scheduler, workers, memory store owner, and consumer of hash-bound capsules. No single GitHub PR can merge both repositories.

## Canonical ownership (one place)

1. **Laya Desk / media / voice / STT** — PR #32 family + #72 (Windows capture).  
2. **Memory / import / personal data** — #25 + #70 + #66.  
3. **RepoIntel consumer + Task DAG / scheduler / workers / evaluator** — Miniature (this repo).  
4. **RepoIntel producer + graph + SHA capsules** — Studious #723+.  
5. **Compute OS (CUDA + ROCm adapters, evidence, budgets)** — #64/#65 family.  
6. **Capital / funding / EU-Japan-US readiness** — #69 + Studious #724 cross-links.  
7. **Creator / music / TikTok** — #67.  
8. **Wearables** — #20 + #68.

## Recommended single-PR shape

**Title suggestion:**  
`docs(krypton): single consolidation of agent swarm, compute OS, media, memory, capital & creator verticals (2026-12-03)`

**Base:** `main` (or the highest stable parent that is still fast-forwardable; currently the #32 / #38 family is the practical base for media/memory work).

**Contents of the one PR:**

1. This consolidation document (or an expanded version of it).
2. One master function catalogue / Task DAG ownership table (lifted & cleaned from #71).
3. Explicit cross-repo handoff contract (SHA-bound capsule only).
4. Staged implementation order:
   - Phase 0: Stabilize Laya #32 + Windows STT #72 (local loopback only).
   - Phase 1: Consent-first import paths (#70) + memory handoff.
   - Phase 2: Compute OS adapters + evidence ledger (#64/#65) — offline/mock first.
   - Phase 3: RepoIntel capsule consumer + isolated workers.
   - Phase 4: Creator / wearable / funding trackers (docs + gates only until Phase 0–2 green).
5. Hard safety invariants (already present in every PR):
   - No background/24×7 capture without explicit per-source opt-in + visible indicator.
   - No RAM dumps, credential scraping, covert recording, auto-publish, live flashloan, auto-merge, or spend.
   - All external actions (GPU, paid APIs, wallets, posts) remain fail-closed / Draft until human approval + evidence.

## What this PR deliberately does **not** do

- Does not merge any existing Draft PR.
- Does not claim runtime tests, GPU runs, or CI green status for stacked branches.
- Does not copy Studious code.
- Does not request merge of this consolidation itself until the owner reviews the order and ownership table.

## Next actions for the human owner

1. Review this document and the ownership table.
2. Decide whether to (a) expand #71 into the single PR, or (b) close the parallel docs PRs and keep only this consolidation + the concrete feature PRs (#72, later #32).
3. Fix Studious #723 CI so the capsule producer is usable.
4. When ready, mark the chosen consolidation PR Ready for Review and request review only on the ownership/contract parts.

---

*Generated by consolidating the open Draft PR metadata and bodies retrieved on 2026-12-03. All original PRs remain authoritative for their specific diffs until closed or merged.*
