# Active Scope — Krypton Portfolio discovery; inference execution remains frozen

**Продуктовая программа:** Krypton Personal Media & Intelligence OS  
**Product status:** DISCOVERY / DESIGN AUTHORISED  
**Inference status:** FROZEN / DISPATCH DISABLED  
**Дата пересмотра:** 2026-12-21

## Родительская цель

Объединить ранее разрозненные направления в одну модульную платформу:
1. Media Studio & Publishing — SoundCloud, YouTube, TikTok, Music Waves.
2. Universal Memory Vault — ChatGPT exports, PC-selected folders, conversation/file library.
3. Voice Studio & Desktop Automation — multi-track capture, transcription, voice-to-task and safe approvals.
4. Secure Automation & Endpoint Protection — malware scanning, sandboxing, signed plugins, least privilege.
5. Secure Data Delivery — cache/CDN, compression and latency reduction for owned/authorized services.
6. Cryptographic Trust / Optional Web3 — signed provenance and integrity receipts; on-chain functions only when justified.
7. Real-Time Agent Control Plane — one canonical orchestration, event ledger, evaluator and out-of-band STOP.

## Разрешено на стадии discovery

- архитектурные документы, API/provider research, requirements, data schemas and threat models;
- mock UI and offline prototypes without paid services, account mutation or broad filesystem access;
- adapter specifications and permission/rights matrices;
- task decomposition and acceptance criteria.

## Не разрешено этим документом

- запускать swarm workers или GPU/cloud instances;
- включать paid APIs, change credentials or provider settings;
- записывать mic/camera/desktop audio or index arbitrary PC folders without explicit local consent;
- publish to SoundCloud/YouTube/TikTok or modify user accounts without per-action authorization;
- read Spotify streams, bypass provider quotas or scrape private content;
- disable Windows Defender, SmartScreen or OS protections;
- sign, send, borrow, deploy, withdraw or spend funds on-chain;
- expose a public endpoint or deploy production infrastructure.

## Inference manifest remains unresolved

The four-accelerator objective remains pending: exact GPU SKUs/topology, host CPU/RAM/NUMA/NVMe/network, provider/region/pricing, model/checkpoint/tokenizer/license, runtime/precision/kernel compatibility, workload/quality baseline, budget/duration/teardown are still TBD.

`dispatch_enabled=false`, `max_active_workers=0`, `max_active_inference_requests=0`, `max_cloud_spend_usd=0`, `paid_api_enabled=false`, `gpu_launch_enabled=false` remain unchanged.

**Important:** not every product workstream needs the four-GPU serving plane. A module that can be validated locally/offline or through an explicitly approved user-authorized connector should not be blocked by unknown GPU SKUs; it still needs its own GoalContract, data permissions, tests and budget envelope.

## Sources of truth

- [Blocker audit and product map](../reviews/UNIFIED_SIDE_PROJECT_BLOCKER_AUDIT_2026-12-21_RU.md)
- [Agent operating contract](../../AGENTS.md)
- [Execution brief](../REPO_EXECUTION_BRIEF_RU.md)
- [Future ideas register](../FUTURE_IDEAS_REGISTER_RU.md)
- [Execution profile](ACTIVE_EXECUTION_PROFILE.json)
