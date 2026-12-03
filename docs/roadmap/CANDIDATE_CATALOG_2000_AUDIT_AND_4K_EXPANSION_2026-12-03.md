# 2,000 Candidate Records — verified catalogue audit and 4K expansion plan

Date: 2026-12-03  
Umbrella PR: https://github.com/BobIvans/miniature-infrence/pull/85  
Canonical product/control plane: BobIvans/miniature-infrence  
Web3 data/research producer: BobIvans/studious-pancake

## Decision

**Keep the existing 2,000 CAND records as the immutable baseline. Do not regenerate or renumber them.** Add a separate compact cross-project context pack. Only after owner/code reconciliation should we populate CAND-2001…CAND-4000 with genuinely new source-backed requirements.

The 4K target is a staged catalogue target, not a permission to manufacture 2,000 more feature names. A new engineering slice of an existing function is a candidate record, not a new function.

## Exact source and validation

Source in the private user Library: PR_CANDIDATES_2000_RU(1).json

- File size: 7,101,383 bytes.
- SHA-256: 73854020dee9743d3af7e3f01c6d5f7d7ea04107fc5e9fce88463093db1edd85
- Schema: occ.pr-candidate-catalog.v2
- Declared and parsed items: 2,000.
- Unique candidate IDs: 2,000; range CAND-0001…CAND-2000.
- Unique titles: 2,000.
- Unique capability IDs: 100.
- Unique function keys: 100.
- Each function key / CAP has exactly 20 engineering-slice records.
- Unique engineering slice names: 20; every slice appears 100 times.
- First 1,000 records preserve the earlier baseline; canonical records SHA-256: 650d6820e77473c10016f8316fa22b795e89c46ac9f74fecde2eda4d8e170c9a.

### What the 2,000 records actually represent

| Measure | Verified value |
|---|---:|
| Candidate records | 2,000 |
| Distinct capabilities / function keys | 100 |
| Slices per capability | 20 |
| Historical OCC target | 88 capabilities / 1,760 records (source JSON target repository: scaling-chrome-extensions) |
| Studious target | 12 capabilities / 240 records |
| Source-normalized records | 720 |
| History-linked crosscut proposals | 1,000 |
| Current-request proposals | 280 |
| Confirmed code gaps in source catalogue | 0 |

All 2,000 currently have:
- state = CANDIDATE_REQUIRES_OWNER_AUDIT;
- proposal_only = true;
- confirmed_missing_in_code = false;
- owner_path = null;
- github_pr_number = null;
- automatic_execution_authorized = false.

Therefore these are **candidate requirements for reconciliation**, not 2,000 implemented functions, not 2,000 proven defects, and not 2,000 PRs.

## Candidate generation structure

The source catalog groups records this way:

| Candidate range | Count | Meaning |
|---|---:|---|
| CAND-0001…CAND-0720 | 720 | 72 source-derived capabilities × 10 original slices |
| CAND-0721…CAND-1000 | 280 | 28 proposed capabilities × 10 original slices |
| CAND-1001…CAND-1720 | 720 | 72 earlier capabilities × 10 additional crosscut slices |
| CAND-1721…CAND-2000 | 280 | 28 proposed capabilities × 10 additional crosscut slices |

The 20 slice names are: contract, input, behavior, failure, recovery, scope, performance, provenance, qualification, experience, schema_evolution, coverage, incremental_cursor, revocation_expiry, batch_atomicity, resource_contention, dependency_drift, replica_corruption, interface_parity and installed_rollout.

Generation basis counts:
- SOURCE_DERIVED_NORMALIZATION_WITH_PROPOSED_ACCEPTANCE: 720;
- ENGINEERING_CROSSCUT_PROPOSAL_LINKED_TO_HISTORY_NOT_INDEPENDENT_CODE_GAP: 1,000;
- ENGINEERING_PROPOSAL_FROM_CURRENT_USER_REQUIREMENTS: 280.

## The 100 distinct capability/function keys

| CAP | Function key | Owner repository |
|---|---|---|
| CAP-001 | import_authorized_export | Miniature/OCC |
| CAP-002 | capture_observed_messages | Miniature/OCC |
| CAP-003 | inventory_attachments | Miniature/OCC |
| CAP-004 | namespace_accounts | Miniature/OCC |
| CAP-005 | queue_local_transcription | Miniature/OCC |
| CAP-006 | transcribe_with_timestamps | Miniature/OCC |
| CAP-007 | flag_uncertain_segments | Miniature/OCC |
| CAP-008 | link_media_derivatives | Miniature/OCC |
| CAP-009 | append_source_version | Miniature/OCC |
| CAP-010 | dedupe_by_identity | Miniature/OCC |
| CAP-011 | verify_roundtrip | Miniature/OCC |
| CAP-012 | restore_checkpoint | Miniature/OCC |
| CAP-013 | index_local_fts | Miniature/OCC |
| CAP-014 | assign_multilabel_categories | Miniature/OCC |
| CAP-015 | link_project_goal | Miniature/OCC |
| CAP-016 | filter_source_rights | Miniature/OCC |
| CAP-017 | separate_claim_from_evidence | Miniature/OCC |
| CAP-018 | record_observation_time | Miniature/OCC |
| CAP-019 | invalidate_stale_derivatives | Miniature/OCC |
| CAP-020 | build_claim_packet | Miniature/OCC |
| CAP-021 | extract_decision_candidates | Miniature/OCC |
| CAP-022 | record_supersession | Miniature/OCC |
| CAP-023 | detect_conflicting_scope | Miniature/OCC |
| CAP-024 | ask_minimum_clarification | Miniature/OCC |
| CAP-025 | compile_goal_spec | Miniature/OCC |
| CAP-026 | dedupe_task_key | Miniature/OCC |
| CAP-027 | resolve_dependencies | Miniature/OCC |
| CAP-028 | choose_next_blocker | Miniature/OCC |
| CAP-029 | index_symbols | Miniature/OCC |
| CAP-030 | expand_contract_context | Miniature/OCC |
| CAP-031 | incremental_git_index | Miniature/OCC |
| CAP-032 | owner_map | Miniature/OCC |
| CAP-033 | map_roadmap_to_pr | Miniature/OCC |
| CAP-034 | pin_ci_head | Miniature/OCC |
| CAP-035 | trace_requirement_change | Miniature/OCC |
| CAP-036 | compare_local_remote | Miniature/OCC |
| CAP-037 | scan_python_ast | Miniature/OCC |
| CAP-038 | rank_smell_by_goal | Miniature/OCC |
| CAP-039 | confirm_with_regression | Miniature/OCC |
| CAP-040 | suppress_reviewed_noise | Miniature/OCC |
| CAP-041 | build_goal_context_pack | Miniature/OCC |
| CAP-042 | serve_readonly_mcp | Miniature/OCC |
| CAP-043 | evaluate_hybrid_retrieval | Miniature/OCC |
| CAP-044 | handoff_between_models | Miniature/OCC |
| CAP-045 | planner_critic_contract | Miniature/OCC |
| CAP-046 | laya_advisory_router | Miniature/OCC |
| CAP-047 | limit_parallel_writers | Miniature/OCC |
| CAP-048 | save_agent_receipt | Miniature/OCC |
| CAP-049 | validate_tool_request | Miniature/OCC |
| CAP-050 | isolated_worktree_job | Miniature/OCC |
| CAP-051 | resume_after_crash | Miniature/OCC |
| CAP-052 | stop_and_revoke | Miniature/OCC |
| CAP-053 | maintain_eval_set | Miniature/OCC |
| CAP-054 | compare_router_baselines | Miniature/OCC |
| CAP-055 | measure_outcome_cost | Miniature/OCC |
| CAP-056 | promote_only_after_eval | Miniature/OCC |
| CAP-057 | discover_watch_only_universe | Studious |
| CAP-058 | verify_protocol_admission | Studious |
| CAP-059 | qualify_sender_free_vertical | Studious |
| CAP-060 | record_market_failures | Studious |
| CAP-061 | build_source_watchlist | Miniature/OCC |
| CAP-062 | cache_public_research | Miniature/OCC |
| CAP-063 | generate_grounded_script | Miniature/OCC |
| CAP-064 | adapt_owned_song | Miniature/OCC |
| CAP-065 | render_goal_cards | Miniature/OCC |
| CAP-066 | show_context_diff | Miniature/OCC |
| CAP-067 | explain_action_cost | Miniature/OCC |
| CAP-068 | export_portable_workspace | Miniature/OCC |
| CAP-069 | enforce_private_namespaces | Miniature/OCC |
| CAP-070 | separate_secret_broker | Miniature/OCC |
| CAP-071 | validate_plugin_manifest | Miniature/OCC |
| CAP-072 | record_effect_audit | Miniature/OCC |
| CAP-073 | push_to_talk_windows | Miniature/OCC |
| CAP-074 | wake_word_opt_in | Miniature/OCC |
| CAP-075 | voice_stop_cancel | Miniature/OCC |
| CAP-076 | native_host_registered_tools | Miniature/OCC |
| CAP-077 | pause_on_session_lock | Miniature/OCC |
| CAP-078 | opt_in_startup_worker | Miniature/OCC |
| CAP-079 | foreground_capture_scope | Miniature/OCC |
| CAP-080 | adaptive_battery_budget | Miniature/OCC |
| CAP-081 | incremental_dom_capture | Miniature/OCC |
| CAP-082 | single_heavy_worker | Miniature/OCC |
| CAP-083 | rollback_windows_package | Miniature/OCC |
| CAP-084 | windows_latency_profile | Miniature/OCC |
| CAP-085 | tenant_service_quotas | Miniature/OCC |
| CAP-086 | coedit_derived_documents | Miniature/OCC |
| CAP-087 | meter_completed_outcomes | Miniature/OCC |
| CAP-088 | chatgpt_library_plugin_ui | Miniature/OCC |
| CAP-089 | offline_sync_conflicts | Miniature/OCC |
| CAP-090 | pilot_activation_measurement | Miniature/OCC |
| CAP-091 | extract_entities_with_evidence | Miniature/OCC |
| CAP-092 | task_receipt_experience | Miniature/OCC |
| CAP-093 | token_account_identity | Studious |
| CAP-094 | coherent_slot_snapshots | Studious |
| CAP-095 | full_cost_candidate_sizing | Studious |
| CAP-096 | quote_staleness_admission | Studious |
| CAP-097 | lender_and_rent_role_evidence | Studious |
| CAP-098 | chronos_laya_holdout | Studious |
| CAP-099 | reuse_pr357_pr358_evidence | Studious |
| CAP-100 | negative_result_reporting | Studious |

## Additional historical catalogs — do not add their counts blindly

An offline context-library artifact from 10 archived source packages contains:
- 485 distinct source-artifact records, 460 distinct source paths, 3,426,318 UTF-8 bytes of extracted source text;
- 228 Laya function catalog IDs (FN-0001…; every status in that catalog is planned);
- 83 action registry entries (definitions only; not proof handlers are installed);
- 65 workflow index entries;
- 250 MEGA backlog tasks;
- 16 workflow-plan objects, 12 historical goals and 36 V7 tasks.

That artifact declares itself private and marks its 485 imported records UNTRUSTED_HISTORICAL_SOURCE. These counts overlap with candidate records and each other. Do not sum them into a single “unique functions” number. Some action definitions include LIVE_EXECUTION effect labels; the catalog is not an authorization source and must never be treated as permission to execute.

## Additional source discovery — Voice AgentOS V4 archive

A separate private archive dated 2026-10-03 was inspected during the 4K discovery pass. Fingerprint and detailed limits are recorded in [KRYPTON_V4_ARCHIVE_FUNCTION_DISCOVERY_2026-12-03.md](KRYPTON_V4_ARCHIVE_FUNCTION_DISCOVERY_2026-12-03.md).

Verified archive inventory:
- 377 unique function names: 273 inherited legacy records, 96 assistant-origin proposals, and 8 additional roll-up entries whose individual provenance still needs review.
- 86 normalized user-idea cards; 78 R&D directions (24 added in that archive); 42 workflow specifications; 160 reference-code function definitions; 12 milestones and 18 open questions.
- The archive contains 45 visible messages (16 user, 29 assistant) from a saved conversation snapshot. This is not 45 conversations and is not an official account export.
- Exact string-key overlap between the 377 names and the existing 100 CAP/function keys is 0. This is only a lexical comparison; semantic duplicates have **not** been resolved.

Admission rules for this source:
- The 273 inherited records may enter a second-batch review queue only after source-span and current-owner reconciliation.
- The 96 assistant-origin proposals are not user-approved requirements. Keep them in a separate suggestion lane unless independently accepted.
- The 8 roll-up-only entries remain provenance-unknown until source paths are confirmed.
- The 42 workflows are compositions/specifications, not 42 additional functions; the 160 reference-code definitions are not proof of installed product capabilities.
- No CAND-2001…CAND-4000 IDs are admitted by this discovery alone. New records remain zero until semantic deduplication, source-span checks, current code/PR review and owner-path confirmation are complete.

**Repository mapping correction:** the raw 2K source JSON stores `target_repository=BobIvans/scaling-chrome-extensions` for 1,760 rows and `BobIvans/studious-pancake` for 240 rows. “Miniature/OCC” is the intended current product-owner grouping, not a verified replacement of every legacy owner path. Preserve the source value and resolve the current owner at the exact repository SHA before task admission.

## 4K expansion — admission contract for CAND-2001…CAND-4000

### Stage 1 — Freeze and reconcile the existing 2K
1. Keep source JSON private; use its SHA-256 and this 100-CAP index as the public review anchor.
2. Keep CAND-0001…CAND-2000 IDs unchanged.
3. Map each CAP/function to exactly one current repository owner.
4. Refresh exact main/head SHAs, open PRs, paths, tests and CI.
5. Assign each slice APPLICABLE / NOT_APPLICABLE, then COVERED / PARTIAL / CONFIRMED_GAP / BLOCKED / UNKNOWN / SUPERSEDED.
6. Do not create a PR from a candidate that is already covered or has no confirmed owner gap.

### Stage 2 — Build the 2K context handoff
Use the companion file KRYPTON_LAYA_CONTEXT_PACK_2K_2026-12-03.md plus KRYPTON_CONTEXT_SOURCES_MANIFEST_2026-12-03.json. The pack summarizes accessible archives and current project truth; it is not a full transcript export. Token count is provider/tokenizer-specific and must be measured by the destination model before dispatch.

### Stage 3 — Populate the second candidate batch only from new evidence
CAND-2001…CAND-4000 may be assigned only when each record has:
- a new or explicitly refined capability key;
- source artifact ID + source hash + message/file span or current user requirement;
- canonical repository and owner path after code audit;
- exact base SHA and existing PR/issue overlap check;
- acceptance criteria and verifiable evidence;
- dependency and privacy/safety labels;
- duplicate_of / supersedes / derived_from links where applicable.

Dedup must compare against all of: 100 CAP, 228 FN definitions, 83 action definitions, 65 workflow definitions, 250 backlog tasks, 16 workflow plans, 12 goals, 36 V7 tasks, current Miniature/Studious code, issues and open PRs.

Do not create a new capability merely by renaming a function, changing language, splitting a single operation into UI/API variants, or multiplying the same capability by more lifecycle slices. Distinguish:
- FUNCTION: new user-visible/technical capability;
- CANDIDATE: one testable requirement or engineering gap;
- SLICE: a dimension of one existing capability;
- WORKFLOW: a composition of existing registered actions;
- TASK: an execution unit with owner/dependencies;
- PR: a reviewable source-code change.

A 4,000-row catalog is useful only if novelty and evidence are real. If fewer than 2,000 genuinely new records survive dedup, publish the actual count and preserve the unused ID range; never pad to hit a headline number.

## Current repository pins

- Miniature main: e8154a68b78229403dda95ef01f59974fa67220e.
- Studious main: 0a0c8ad9b58d866eab3e8dbac5e7b9d6c241fb54.
- Miniature PR #85 remains open Draft; this umbrella PR is documentation, not a merge.
- Studious PR #728 remains open Draft and defines the read-only producer contract; the consumer/runtime still needs separate owner implementation.
- Issue #86 is the read-only/draft-only AMD, inference, FX/Web3 and financing research work package.

Safety invariant: production-ready-default-off; live_enabled=false; sign_enabled=false; send_enabled=false; execution_authority=NONE.
