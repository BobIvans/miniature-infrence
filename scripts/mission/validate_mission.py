#!/usr/bin/env python3
"""Dependency-free validation for the single-parent Command Center mission."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[2]
MISSION_DIR = ROOT / "docs" / "mission"
MANIFEST_PATH = MISSION_DIR / "AGENT_WAVE_LAUNCH_MANIFEST_2026-12-04.json"
START_HERE = MISSION_DIR / "START_HERE_SINGLE_PR_SWARM.md"
DECISION_SCHEMA_PATH = ROOT / "schemas" / "decision_receipt.schema.json"
ARTIFACT_RECEIPT_SCHEMA_PATH = ROOT / "schemas" / "artifact_receipt.schema.json"
COMPUTE_CHECKPOINT_SCHEMA_PATH = ROOT / "schemas" / "compute_checkpoint_manifest.schema.json"
COMPUTE_RESUME_SCHEMA_PATH = ROOT / "schemas" / "compute_resume_receipt.schema.json"
COMPUTE_FAILOVER_SCHEMA_PATH = ROOT / "schemas" / "compute_failover_policy.schema.json"
WEB_SOURCE_EVIDENCE_SCHEMA_PATH = ROOT / "schemas" / "web_source_evidence.schema.json"
AGENT_OBSERVABILITY_SCHEMA_PATH = ROOT / "schemas" / "agent_observability_snapshot.schema.json"
ASSISTANT_CONTEXT_ITEM_SCHEMA_PATH = ROOT / "schemas" / "assistant_context_item.schema.json"
ASSISTANT_CONTEXT_CLAIM_SCHEMA_PATH = ROOT / "schemas" / "assistant_context_claim_receipt.schema.json"
CONVERSATION_SEGMENT_SCHEMA_PATH = ROOT / "schemas" / "conversation_segment_manifest.schema.json"
WEB_EGRESS_POLICY_SCHEMA_PATH = ROOT / "schemas" / "web_egress_policy.schema.json"
RESOURCE_FRICTION_EVENT_SCHEMA_PATH = ROOT / "schemas" / "resource_friction_event.schema.json"
OPTIMIZATION_PROPOSAL_SCHEMA_PATH = ROOT / "schemas" / "optimization_proposal.schema.json"
STORAGE_FORMAT_MANIFEST_SCHEMA_PATH = ROOT / "schemas" / "storage_format_manifest.schema.json"
TELEGRAM_MIRROR_RECEIPT_SCHEMA_PATH = ROOT / "schemas" / "telegram_mirror_receipt.schema.json"
LOCAL_PC_ACCESS_REQUEST_SCHEMA_PATH = ROOT / "schemas" / "local_pc_access_request.schema.json"
LOCAL_PC_CAPABILITY_GRANT_SCHEMA_PATH = ROOT / "schemas" / "local_pc_capability_grant.schema.json"
LOCAL_PC_ACCESS_REQUEST_V2_SCHEMA_PATH = ROOT / "schemas" / "local_pc_access_request_v2.schema.json"
LOCAL_PC_CAPABILITY_GRANT_V2_SCHEMA_PATH = ROOT / "schemas" / "local_pc_capability_grant_v2.schema.json"
PARTICIPATION_CONSENT_SCHEMA_PATH = ROOT / "schemas" / "participation_consent.schema.json"
EVALUATION_POLICY_SCHEMA_PATH = ROOT / "schemas" / "evaluation_policy.schema.json"
ACCELERATOR_BACKEND_PROFILE_SCHEMA_PATH = ROOT / "schemas" / "accelerator_backend_profile.schema.json"
RESOURCE_CONTRIBUTION_OFFER_SCHEMA_PATH = ROOT / "schemas" / "resource_contribution_offer.schema.json"
RESOURCE_RESERVATION_SCHEMA_PATH = ROOT / "schemas" / "resource_reservation.schema.json"
NEXT_ACTION_CANDIDATE_SCHEMA_PATH = ROOT / "schemas" / "next_action_candidate.schema.json"
INTENT_RECONCILIATION_RECEIPT_SCHEMA_PATH = ROOT / "schemas" / "intent_reconciliation_receipt.schema.json"
PROVIDER_ROUTE_POLICY_SCHEMA_PATH = ROOT / "schemas" / "provider_route_policy.schema.json"
AGENT_LOOP_POLICY_SCHEMA_PATH = ROOT / "schemas" / "agent_loop_policy.schema.json"
AGENT_LOOP_EXTENSION_SCHEMA_PATH = ROOT / "schemas" / "agent_loop_extension_request.schema.json"
TASK_SPEC_SCHEMA_PATH = ROOT / "schemas" / "task_spec.schema.json"
EVENT_ENVELOPE_SCHEMA_PATH = ROOT / "schemas" / "agent_event_envelope.schema.json"

REQUIRED_TRACE = [
    "AIM", "TOPIC", "IDEA", "FUNCTION", "TASK", "RUN",
    "EVENT", "ARTIFACT", "TEST", "EVALUATION", "DECISION",
]
REQUIRED_DOCS = [
    "START_HERE_SINGLE_PR_SWARM.md",
    "MASTER_AGENT_SWARM_LAUNCH_CONTRACT_2026-12-04.md",
    "AGENT_WAVE_LAUNCH_MANIFEST_2026-12-04.json",
    "COMMAND_CENTER_MASTER_CONTEXT_2026-12-04.md",
    "PARALLEL_LAUNCH_PLAN_2026-12-04.md",
    "FUNCTION_PRIORITY_AND_OBSERVABILITY_GRAPH_2026-12-04.md",
    "MEMORY_RETRIEVAL_TYPE2_BENCHMARK_PLAN_2026-12-04.md",
    "AGENT_RESERVATION_AND_WORKTREE_STATE_CONTRACT_2026-12-04.md",
    "CHUNKED_INGESTION_AND_MULTI_INDEX_RETRIEVAL_2026-12-04.md",
    "ARCHITECTURE_GAP_AUDIT_AND_FOUNDATION_EXECUTION_2026-12-04.md",
    "AGENT_FLOOR_OBSERVATION_FACTORY_2026-12-04.md",
    "DIRECT_LOCAL_PC_AGENT_NO_EXTENSION_2026-12-04.md",
    "INKLING_2_MINI_MI300X_COMPATIBILITY_AND_LAUNCH_GATE_2026-12-04.md",
    "CONSENTED_EXPERIMENTAL_ROUTING_AND_USER_RESOURCE_CONTRIBUTION_2026-12-04.md",
    "ADAPTIVE_AGENT_AUTONOMY_AND_ESCALATION_2026-12-04.md",
    "HISTORICAL_INTENT_GAP_AUDIT_2026-12-04.md",
    "PLATFORM_ECOSYSTEM_USER_PARTICIPATION_AND_MULTIMODAL_FACTORY_2026-12-04.md",
    "DATA_CAPTURE_AND_LOW_COST_STORAGE_ARCHITECTURE_2026-12-04.md",
    "EDITOR_AGENT_RUNTIME_AND_GPU_PORTABILITY_DECISION_2026-12-04.md",
    "CONTINUOUS_PARALLEL_INFERENCE_OPTIMIZATION_LOOP_2026-12-04.md",
    "INKLING_INTERNET_TAB_SWARM_AND_CROSS_INSTANCE_CONTINUITY_2026-12-04.md",
    "AUTOMATIC_FUNCTION_BACKLOG_AND_REPOSITORY_INTELLIGENCE_2026-12-04.md",
    "REALTIME_OBSERVABILITY_AND_ASSISTANT_CONTEXT_RELAY_2026-12-04.md",
    "LOW_COST_CONTINUOUS_COMMAND_CENTER_AND_SAFE_EGRESS_2026-12-04.md",
    "RESOURCE_SELF_OPTIMIZATION_ADAPTIVE_EGRESS_TELEGRAM_AND_FORMATS_2026-12-04.md",
    "OPEN_SOURCE_AGENT_IDE_AND_HARNESS_RUNTIME_EVALUATION_2026-12-04.md",
    "GOLDEN_DATA_AGENT_FLOORS_AND_CONSENTED_PARTNER_DISCOVERY_2026-12-04.md",
    "MULTI_AGENT_FRAMEWORK_FAILURE_MODES_AND_OPEN_SOTA_2026-12-05.md",
    "STARTUP_FUNDING_TELEGRAM_ARCHIVE_AND_MARKET_EXPANSION_2026-12-05.md",
]
REQUIRED_DECISION_FIELDS = {
    "schema_version", "decision_id", "mission_id", "decision_type",
    "subject_ids", "source_ids", "alternatives", "evidence", "verdict",
    "reviewer", "confidence", "rationale", "created_at", "policy_version",
    "consequence_severity", "human_approval", "reversible",
}


class ValidationError(RuntimeError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValidationError(message)


def unique_ids(items: list[dict], field: str, label: str) -> set[str]:
    values = [item.get(field) for item in items]
    require(all(isinstance(value, str) and value for value in values),
            f"{label}: every record needs a non-empty {field}")
    require(len(values) == len(set(values)),
            f"{label}: duplicate {field} values")
    return set(values)


def validate_manifest() -> tuple[int, int, int]:
    require(MANIFEST_PATH.is_file(), f"missing manifest: {MANIFEST_PATH}")
    try:
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValidationError(f"invalid mission JSON: {exc}") from exc

    required_top = {
        "schema_version", "mission_id", "state", "canonical_repository",
        "canonical_branch", "language", "source_repositories", "entrypoint",
        "launch_defaults", "trigger_policy", "concurrent_edit_policy",
        "task_dispatch_policy", "local_pc_execution_policy", "inference_provider_policy",
        "user_contribution_policy", "evaluation_policy", "architecture_review_policy",
        "durability_policy", "editor_runtime_policy", "accelerator_backend_policy",
        "execution_model", "parallel_workstreams", "trace_chain", "roles", "waves",
        "priority_bands", "acceptance", "model_launch_policy",
        "observer_telemetry_policy", "assistant_context_relay_policy",
        "external_floor_policy", "golden_data_policy", "partner_discovery_policy",
    }
    missing = required_top - set(manifest)
    require(not missing, f"manifest missing top-level keys: {sorted(missing)}")
    require(manifest["mission_id"] == "CC-MASTER-2026-12-04",
            "unexpected mission_id")
    require(manifest["canonical_repository"] == "BobIvans/miniature-infrence",
            "canonical repository must remain Miniature")
    require(manifest["language"].get("agent_and_repo") == "en",
            "agent/repository working language must be English")
    require(manifest["language"].get("user_chat") == "ru",
            "user-facing chat language must remain Russian")
    require(manifest["entrypoint"].get("kind") == "single_parent_pull_request",
            "entrypoint must be a single parent PR")
    require(manifest["entrypoint"].get("current_runtime_status") == "NOT_IMPLEMENTED",
            "do not mark the GitHub comment trigger implemented by documentation alone")

    dispatch = manifest["task_dispatch_policy"]
    require(dispatch.get("manifest_is_plan_only") is True,
            "mission manifest must remain a plan, not a direct worker command")
    require(dispatch.get("task_spec_schema") == "../../schemas/task_spec.schema.json",
            "task dispatch must point to the canonical TaskSpec schema")
    for key in (
        "dispatch_requires_valid_task_spec",
        "dispatch_requires_exact_base_sha",
        "dispatch_requires_source_context_refs",
        "dispatch_requires_path_interface_ownership",
        "dispatch_requires_acceptance_criteria",
        "dispatch_requires_approved_budget",
    ):
        require(dispatch.get(key) is True, f"task dispatch requires {key}")
    require(dispatch.get("agents_may_infer_missing_fields") is False,
            "agents must not infer missing execution-contract fields")
    require(dispatch.get("auto_dispatch") is False,
            "automatic dispatch must remain disabled until a qualified runtime exists")

    local_pc = manifest["local_pc_execution_policy"]
    require(local_pc.get("direct_local_agent_in_miniature") is True,
            "direct Local PC Agent must be owned by Miniature")
    require(local_pc.get("scaling_chrome_extensions_required") is False,
            "Scaling Chrome Extensions must not be required for direct PC control")
    require(local_pc.get("browser_extension_required") is False,
            "direct PC control must not require a browser extension")
    require(local_pc.get("device_pairing_required") is True
            and local_pc.get("short_lived_scoped_capability_grant_required") is True
            and local_pc.get("visible_session_and_stop_required") is True,
            "local PC control requires paired, scoped, visible and revocable access")
    require(local_pc.get("localhost_listener_exposed") is False,
            "hosted control must not rely on an unauthenticated localhost listener")
    require(local_pc.get("copied_browser_cookies_allowed") is False,
            "browser sessions must never be copied into an automation profile")


    telemetry_policy = manifest["observer_telemetry_policy"]
    require(telemetry_policy.get("source_of_truth") == "CANONICAL_EVENTSTORE_AND_INFERENCE_RUNTIME_COUNTERS",
            "observability must use canonical events and real inference counters")
    require(telemetry_policy.get("snapshot_target_interval_seconds") == 1
            and telemetry_policy.get("heartbeat_stale_after_seconds") == 15
            and telemetry_policy.get("ui_event_to_render_target_p95_ms") == 2000,
            "observability cadence/freshness SLOs must be explicit")
    require(telemetry_policy.get("aggregate_output_rate_formula") ==
            "SUM_UNIQUE_OUTPUT_TOKENS_IN_SHARED_WALL_WINDOW_DIVIDED_BY_WINDOW_SECONDS",
            "combined token rate must use one shared wall-clock window and unique tokens")
    require(telemetry_policy.get("estimated_values_must_be_labelled") is True
            and telemetry_policy.get("unavailable_values") == "NULL_OR_UNKNOWN_NOT_ZERO"
            and telemetry_policy.get("live_confirmed_requires_host_process_observation") is True,
            "telemetry must label estimates, preserve unknowns and require host liveness evidence")
    require(telemetry_policy.get("github_per_heartbeat_or_token_event") is False
            and telemetry_policy.get("collect_full_prompts") is False
            and telemetry_policy.get("collect_hidden_chain_of_thought") is False,
            "telemetry must avoid GitHub event spam, prompt capture and hidden reasoning")

    context_policy = manifest["assistant_context_relay_policy"]
    require(context_policy.get("identity") == "IMMUTABLE_CONTEXT_ITEM_IDENTITY_AND_SHA256"
            and context_policy.get("duplicate_policy") ==
            "EXACT_LINK_ONLY; NEAR_DUPLICATE_REVIEW_CANDIDATE; NEVER_AUTO_MERGE",
            "context relay must preserve source identity and avoid automatic semantic merges")
    require(context_policy.get("atomic_claim_lease") is True
            and context_policy.get("monotonic_claim_generation") is True
            and context_policy.get("append_only_acknowledgements") is True
            and context_policy.get("applied_requires_exact_evidence_receipt") is True,
            "context relay requires atomic claims and evidence-backed acknowledgements")
    require(context_policy.get("cross_chat_shared_context_window") is False
            and context_policy.get("assistant_session_id_source") ==
            "CALLER_SUPPLIED_LABEL_NOT_PRIVATE_PLATFORM_ID",
            "parallel chats must remain independent contexts with explicit caller identities")
    require(context_policy.get("free_chat_context_seed_target_tokens") == 8000
            and context_policy.get("free_chat_context_seed_hard_cap_tokens") == 10000
            and context_policy.get("context_budgets_are_advisory_and_dynamic") is True,
            "Free chat context packing must remain conservative and dynamically adjustable")


    durability_policy = manifest["durability_policy"]
    storage_policy = durability_policy.get("storage_cost_profile", {})
    require(storage_policy.get("canonical_metadata_store") == "POSTGRES_EVENTSTORE_ADAPTER"
            and storage_policy.get("large_object_store_first_candidate") == "CLOUDFLARE_R2"
            and storage_policy.get("queue_is_source_of_truth") is False
            and storage_policy.get("raw_archives_in_postgres") is False
            and storage_policy.get("owner_approval_required_before_paid_upgrade_or_provisioning") is True,
            "low-cost storage policy must separate Postgres metadata, private object bytes, transient queues and owner-approved spend")

    continuity_policy = durability_policy.get("conversation_continuity", {})
    require(continuity_policy.get("stable_visible_thread_id") is True
            and continuity_policy.get("internal_execution_segments") is True
            and continuity_policy.get("new_chat_action_required") is False
            and continuity_policy.get("original_messages_immutable") is True
            and continuity_policy.get("summaries_are_derived_only") is True
            and continuity_policy.get("infinite_context_claim_allowed") is False
            and continuity_policy.get("infinite_bandwidth_claim_allowed") is False
            and continuity_policy.get("chatgpt_consumer_ui_control_claim_allowed") is False,
            "conversation continuity must preserve source history while rejecting infinite-context and ChatGPT UI-control claims")

    egress_policy = durability_policy.get("web_egress", {})
    require(egress_policy.get("default_route") == "CLOUD_DATACENTER_EGRESS_OR_AUTHORIZED_SEARCH_API"
            and egress_policy.get("local_residential_ip_egress") is False
            and egress_policy.get("contributor_residential_egress_for_swarm") is False
            and egress_policy.get("shared_per_host_rate_limiter") is True
            and egress_policy.get("honor_retry_after") is True
            and egress_policy.get("stop_on_403_or_captcha") is True
            and egress_policy.get("proxy_rotation_to_bypass_blocks") is False
            and egress_policy.get("rpc_traffic_is_separate_pool") is True,
            "web egress must protect residential IPs, enforce shared per-host quotas and isolate chain RPC")
    roles = manifest["roles"]
    waves = manifest["waves"]
    bands = manifest["priority_bands"]
    require(isinstance(roles, list) and roles, "roles must be a non-empty list")
    require(isinstance(waves, list) and waves, "waves must be a non-empty list")
    require(isinstance(bands, list) and bands, "priority_bands must be a non-empty list")

    role_ids = unique_ids(roles, "id", "roles")
    wave_ids = unique_ids(waves, "id", "waves")
    unique_ids(bands, "id", "priority bands")

    task_records: list[dict] = []
    task_wave_index: dict[str, int] = {}
    for wave_index, wave in enumerate(waves):
        require(isinstance(wave.get("tasks"), list) and wave["tasks"],
                f"wave {wave.get('id')} has no tasks")
        task_records.extend(wave["tasks"])

    task_ids = unique_ids(task_records, "id", "tasks")
    task_wave_index = {
        task["id"]: wave_index
        for wave_index, wave in enumerate(waves)
        for task in wave["tasks"]
    }
    dependency_graph: dict[str, list[str]] = {}
    for task in task_records:
        task_id = task["id"]
        require(task.get("owner") in role_ids,
                f"task {task_id} has unknown owner {task.get('owner')}")
        dependencies = task.get("dependencies", [])
        require(isinstance(dependencies, list),
                f"task {task_id}: dependencies must be a list")
        require(len(dependencies) == len(set(dependencies)),
                f"task {task_id}: duplicate dependencies")
        dependency_graph[task_id] = dependencies
        for dependency in dependencies:
            require(dependency in task_ids,
                    f"task {task_id} has unknown dependency {dependency}")
            require(
                task_wave_index[dependency] <= task_wave_index[task_id],
                f"task {task_id} depends on later-wave task {dependency}",
            )

    visiting: set[str] = set()
    visited: set[str] = set()

    def visit_task(task_id: str) -> None:
        if task_id in visiting:
            raise ValidationError(f"task dependency cycle detected at {task_id}")
        if task_id in visited:
            return
        visiting.add(task_id)
        for dependency in dependency_graph[task_id]:
            visit_task(dependency)
        visiting.remove(task_id)
        visited.add(task_id)

    for task_id in task_ids:
        visit_task(task_id)

    task_by_id = {task["id"]: task for task in task_records}
    required_observation_tasks = ("W1-07", "W1-08", "W1-09", "W1-10", "W1-11", "W1-12", "W1-13", "W1-14")
    for task_id in required_observation_tasks:
        task = task_by_id.get(task_id)
        require(task is not None, f"required observation infrastructure task missing: {task_id}")
        require(bool(task.get("paths")), f"{task_id} must declare owned paths")
        require(bool(task.get("acceptance")), f"{task_id} must declare acceptance criteria")
        for field in ("required_artifacts", "interfaces", "budget_profile", "risk_tier", "non_goals"):
            require(field in task and task[field], f"{task_id} must declare {field}")
    for task_id in task_ids:
        task = task_by_id[task_id]
        require(task.get("budget_profile") != "AUTO_SPEND",
                f"{task_id} cannot request automatic spend")

    observation_task = task_by_id.get("W1-07")
    require(observation_task is not None,
            "W1-07 Agent Floor and iteration-handoff task is required")
    require(observation_task.get("owner") == "M1-001",
            "W1-07 must be owned by History Capture and Recovery")
    require(set(observation_task.get("paths", [])) >= {
        "src/inference_factory/observation/__init__.py",
        "src/inference_factory/observation/floor.py",
        "tests/observation/test_floor.py",
    }, "W1-07 must own only the projector entrypoints and unit tests")
    projection_task = task_by_id["W1-13"]
    require(set(projection_task.get("dependencies", [])) >= {
        "W1-07", "W1-08", "W1-09", "W1-10"
    }, "W1-13 must wait for the projector, event cursor, telemetry and host supervisor")
    observer_task = task_by_id["W1-11"]
    require("W1-13" in observer_task.get("dependencies", []),
            "W1-11 Observer API/SSE must depend on the durable Agent Floor projection")
    e2e_task = task_by_id["W1-14"]
    require(set(e2e_task.get("dependencies", [])) >= {
        "W1-05", "W1-11", "W1-13"
    }, "W1-14 must independently qualify the secured projection and observer path")
    inspector_task = task_by_id.get("W2-05")
    require(inspector_task is not None and set(inspector_task.get("dependencies", [])) >= {
        "W1-07", "W1-11", "W1-13", "W1-14"
    }, "W2-05 Agent Inspector must wait for the full Agent Floor runtime qualification")

    local_pc_task = task_by_id.get("W2-08")
    require(local_pc_task is not None and local_pc_task.get("owner") == "M1-004",
            "W2-08 direct Windows Local PC Agent task is required and must be owned by M1-004")
    require(set(local_pc_task.get("dependencies", [])) >= {
        "W1-01", "W1-04", "W1-09", "W1-10", "W1-11", "W1-12"
    }, "W2-08 must use the authenticated Mission API, TaskSpec, event and observer foundations")
    require("W0-03" not in local_pc_task.get("dependencies", [])
            and "W3-01" not in local_pc_task.get("dependencies", []),
            "W2-08 must not depend directly on Scaling audit or optional browser integration")
    for field in ("paths", "acceptance", "required_artifacts", "interfaces",
                  "budget_profile", "risk_tier", "non_goals"):
        require(bool(local_pc_task.get(field)),
                f"W2-08 must declare {field}")
    for prerequisite in ("W1-01", "W1-03", "W1-04"):
        require("W0-03" not in task_by_id[prerequisite].get("dependencies", []),
                f"{prerequisite} must not block on optional Scaling adapter audit")

    def transitive_dependencies(root_task_id: str) -> set[str]:
        found: set[str] = set()
        pending = list(task_by_id[root_task_id].get("dependencies", []))
        while pending:
            dependency = pending.pop()
            if dependency in found:
                continue
            found.add(dependency)
            pending.extend(task_by_id[dependency].get("dependencies", []))
        return found

    require(any("browser notification" in item.lower() and "in-tab" in item.lower()
                for item in task_by_id["W2-08"].get("acceptance", [])),
            "W2-08 must keep in-tab approval functional even if browser notifications are denied")

    local_pc_dependency_closure = transitive_dependencies("W2-08")
    require("W0-03" not in local_pc_dependency_closure,
            "W2-08 must not transitively depend on the optional Scaling adapter audit")
    require("W3-01" not in local_pc_dependency_closure,
            "W2-08 must not transitively depend on the later optional browser integration")

    observation_paths: list[tuple[str, str]] = []
    for task_id in required_observation_tasks:
        task = task_by_id[task_id]
        for raw_path in task.get("paths", []):
            path = raw_path.replace("\\\\", "/").strip("/")
            require(path and not path.startswith("../") and "/../" not in path,
                    f"{task_id} has an unsafe owned path: {raw_path}")
            for prior_path, prior_task_id in observation_paths:
                overlaps = (
                    path == prior_path
                    or path.startswith(prior_path + "/")
                    or prior_path.startswith(path + "/")
                )
                require(not overlaps,
                        f"observation path collision: {task_id}:{path} overlaps {prior_task_id}:{prior_path}")
            observation_paths.append((path, task_id))

    require(manifest["trace_chain"] == REQUIRED_TRACE,
            "trace_chain must preserve the complete aim-to-decision evidence path")

    concurrency = manifest["concurrent_edit_policy"]
    require(concurrency.get("one_mission_pr") is True,
            "single parent PR policy must remain enabled")
    require(concurrency.get("separate_worker_branch") is True,
            "each coding task needs a separate branch")
    require(concurrency.get("separate_cloud_workspace") is True,
            "each coding task needs an isolated workspace")
    require(concurrency.get("exclusive_path_lease") is True,
            "exclusive path/interface leases are required")
    require(concurrency.get("exclusive_interface_lease") is True,
            "shared schema/API interface leases are required")
    require(concurrency.get("monotonic_fencing_tokens") is True,
            "monotonic fencing tokens are required")
    require(concurrency.get("atomic_claim_transaction") is True,
            "task/path/interface claim acquisition must be atomic")
    require(concurrency.get("workers_push_to_parent_branch") is False,
            "workers must not write directly to the parent PR branch")
    require(concurrency.get("single_integration_writer") is True,
            "exactly one integration writer must own the parent branch")
    require(concurrency.get("patch_bundle_required") is True,
            "immutable Patch Bundles are required")
    require(concurrency.get("independent_evaluator_required") is True,
            "independent evaluation is required")
    for key in (
        "lease_generation_required_for_heartbeat_release_submit",
        "transactional_event_and_projection",
        "durable_checkpoint_recovery",
    ):
        require(concurrency.get(key) is True, f"{key} must remain required")

    first_tab = manifest["acceptance"].get("first_usable_tab_requires", [])
    require(isinstance(first_tab, list), "first_usable_tab_requires must be a list")
    for key in (
        "agent_floor_projection",
        "iteration_handoff",
        "truthful_agent_liveness",
        "snapshot_cursor_replay",
        "task_spec_dispatch_gate",
        "event_envelope_contract",
    ):
        require(key in first_tab, f"first usable tab requires {key}")

    require("W1-12" in task_by_id["W1-01"].get("dependencies", []),
            "mission command dispatch must depend on validated TaskSpec compiler")

    pc_policy = manifest["local_pc_execution_policy"]
    for key in (
        "direct_local_agent_in_miniature",
        "in_tab_approval_required",
        "browser_notification_is_advisory_only",
        "notification_click_never_grants_access",
        "grants_bind_exact_request_hash",
        "grants_bind_task_spec_hash_and_device_target",
        "grants_short_lived_and_revocable",
        "cli_execution_argv_only",
        "process_spawn_shell_false",
        "workspace_cwd_root_confined",
        "executable_allowlist_required",
        "action_timeout_and_output_cap_required",
        "separate_capabilities_for_browser_desktop_input_files_and_capture",
    ):
        require(pc_policy.get(key) is True,
                f"local PC execution policy requires {key}")
    require(pc_policy.get("unrestricted_shell_default") is False
            and pc_policy.get("administrator_privileges_default") is False
            and pc_policy.get("screen_microphone_camera_capture_default") is False,
            "local PC shell, admin and capture must remain disabled by default")
    require(pc_policy.get("approval_choices") == ["DENY", "ALLOW_ONCE", "ALLOW_FOR_TASK", "ALLOW_FOR_WORKSPACE"],
            "local PC approval choices must include bounded workspace-session approval")
    require(pc_policy.get("advanced_general_shell_opt_in") is True
            and pc_policy.get("advanced_shell_default_enabled") is False
            and pc_policy.get("general_shell_requires_exact_request_preview") is True
            and pc_policy.get("general_shell_grant_is_device_and_scope_bound") is True
            and pc_policy.get("general_shell_runs_as_signed_in_user") is True
            and pc_policy.get("admin_or_system_elevation_requires_separate_os_confirmation") is True
            and pc_policy.get("general_shell_not_blocked_for_novelty_alone") is True,
            "advanced user-authorized commands must be explicit, visible, scoped and non-admin by default")
    require(pc_policy.get("v2_request_schema") == "schemas/local_pc_access_request_v2.schema.json"
            and pc_policy.get("v2_grant_schema") == "schemas/local_pc_capability_grant_v2.schema.json",
            "Local PC Agent must reference v2 request/grant contracts")

    provider_policy = manifest["inference_provider_policy"]
    for key in ("official_integration_only", "dynamic_quota_and_terms_refresh_required",
                "provider_data_use_policy_required", "unknown_data_use_policy_blocks_private_payloads",
                "experimental_model_requires_separate_opt_in",
                "training_consent_separate_from_inference_consent",
                "chatgpt_plan_usage_must_be_same_user_and_non_pooled",
                "no_consumer_cookie_scraping_or_account_rotation"):
        require(provider_policy.get(key) is True, f"provider routing policy requires {key}")

    contribution_policy = manifest["user_contribution_policy"]
    for key in ("purpose_specific_consent_required", "all_optional_contributions_off_by_default",
                "app_remains_usable_when_optional_contributions_refused",
                "model_training_requires_separate_opt_in",
                "experimental_inference_requires_separate_opt_in",
                "user_can_pause_or_withdraw_resources",
                "resource_metering_and_settlement_receipt_required",
                "ram_is_reserved_per_node_not_network_pooled",
                "residential_egress_requires_destination_allowlist",
                "cross_user_sharing_requires_separate_opt_in",
                "training_data_rights_and_lineage_review_required",
                "production_activation_requires_legal_and_security_review"):
        require(contribution_policy.get(key) is True, f"user contribution policy requires {key}")
    require(contribution_policy.get("unrestricted_open_proxy") is False,
            "residential egress must not be an unrestricted open proxy")

    model_policy = manifest["model_launch_policy"]
    require(model_policy.get("requested_model_id") == "thinkingmachines/Inkling-2-Mini",
            "requested model must be exact Inkling 2 Mini checkpoint")
    require(model_policy.get("accelerator_target") == "AMD Instinct MI300X"
            and model_policy.get("architecture_target") == "gfx942",
            "active Inkling launch target must remain one MI300X/gfx942")
    require(model_policy.get("current_compatibility_status") == "BLOCKED_PLATFORM_COMPATIBILITY",
            "Inkling 2 Mini on MI300X must remain blocked until a pinned supported runtime is proven")
    require(model_policy.get("auto_gpu_provision") is False
            and model_policy.get("allow_cloud_launch_before_explicit_owner_spend_approval") is False
            and model_policy.get("allow_weight_download_before_compatibility_and_approval") is False,
            "model download and GPU launch must stay approval-gated")
    require(model_policy.get("internal_model_loop_passes") == 3
            and model_policy.get("internal_model_loop_may_be_modified") is False,
            "Inkling internal three-pass architecture must not be modified by the agent loop governor")
    require(model_policy.get("loop_policy_schema") == "schemas/agent_loop_policy.schema.json",
            "Inkling runtime must reference the bounded outer agent loop policy")
    pilot = model_policy.get("pilot_loop_defaults", {})
    pilot_expected = {
        "max_agent_steps": 8,
        "max_model_calls": 12,
        "max_tool_calls": 20,
        "max_retries": 2,
        "max_child_tasks": 0,
        "max_recursion_depth": 0,
        "max_new_tokens_per_call": 4096,
        "max_wall_seconds": 900,
        "model_request_timeout_seconds": 120,
        "tool_timeout_seconds": 120,
        "repeated_action_limit": 2,
        "no_progress_window": 2,
    }
    require(all(pilot.get(key) == value for key, value in pilot_expected.items()),
            "pilot AgentLoopPolicy ceilings changed without updating the mission qualification")
    require(pilot.get("retry_only_idempotent_tools") is True
            and pilot.get("pause_on_stagnation") is True
            and pilot.get("propagate_stop") is True
            and pilot.get("on_limit") == "CHECKPOINT_AND_PAUSE"
            and pilot.get("same_profile_retry_after_stall") is False,
            "pilot loop policy must checkpoint, pause on stagnation and prohibit same-profile automatic relaunch")
    require("model_internal_loop_not_confused_with_agent_loop" in
            manifest["acceptance"].get("first_parallel_qualification", []),
            "qualification must distinguish model architecture passes from outer agent loops")

    decision_runtime = manifest["acceptance"].get("decision_runtime_requires", [])
    require(isinstance(decision_runtime, list), "decision_runtime_requires must be a list")
    for key in (
        "artifact_receipt_hash_and_acl_verified",
        "evaluation_receipt_separate_from_decision_receipt",
        "decision_sources_and_evidence_resolve",
        "alternatives_and_supporting_contradicting_evidence_present",
        "reviewer_confidence_calibration_and_rationale_present",
        "high_consequence_requires_human_approval",
        "decision_receipts_append_only_with_supersession",
        "artifact_only_outcome_creates_no_fake_decision",
    ):
        require(key in decision_runtime, f"decision runtime requires {key}")

    parallel_acceptance = manifest["acceptance"].get(
        "first_parallel_qualification", []
    )
    require(isinstance(parallel_acceptance, list),
            "first_parallel_qualification must be a list")
    for key in (
        "atomic_claim_race_single_owner",
        "path_interface_overlap_denied",
        "stale_generation_heartbeat_release_submit_rejected",
        "concurrent_budget_no_overcommit",
        "process_tree_stop_qualified",
        "event_projection_atomicity",
        "checkpoint_recovery_after_restart",
        "false_live_state_zero",
        "handoff_provenance_preserved",
        "replay_cursor_no_event_loss",
        "task_spec_invalid_blocks_dispatch",
        "task_spec_hash_pins_context_and_base",
        "event_idempotency_no_duplicate_activity",
    ):
        require(key in parallel_acceptance,
                f"parallel qualification requires {key}")

    defaults = manifest["launch_defaults"]
    require(defaults["initial_coding_workers_min"] == 1
            and defaults["initial_coding_workers_max"] == 1
            and defaults["first_real_overlap_test"] == 2,
            "MVP must qualify one real worker before the first two-worker overlap test")
    require(defaults.get("evaluator_count") == 1
            and defaults.get("evaluator_is_process_not_model") is True,
            "one independent evaluator process is required, not one mandatory evaluator LLM")
    for key in ("auto_spend", "auto_gpu_provision", "auto_merge",
                "auto_deploy", "wallet_signing", "transaction_sending"):
        require(defaults.get(key) is False, f"{key} must remain disabled by default")

    for name in REQUIRED_DOCS:
        require((MISSION_DIR / name).is_file(),
                f"required mission document is missing: {name}")

    for schema_path, required_fields, label in (
        (ARTIFACT_RECEIPT_SCHEMA_PATH, {
            "schema_version", "artifact_id", "mission_id", "task_id", "run_id", "kind",
            "media_type", "content_sha256", "byte_length", "storage", "created_at",
            "created_by", "source_ids", "access", "retention_policy", "integrity",
        }, "ArtifactReceipt"),
        (LOCAL_PC_ACCESS_REQUEST_SCHEMA_PATH, {
            "schema_version", "request_id", "mission_id", "task_id", "run_id", "session_id",
            "device_id", "task_spec_sha256", "requested_at", "expires_at", "capability",
            "target", "action_preview", "idempotency_key", "request_sha256",
        }, "LocalPcAccessRequest"),
        (LOCAL_PC_CAPABILITY_GRANT_SCHEMA_PATH, {
            "schema_version", "grant_id", "request_id", "request_sha256", "task_spec_sha256",
            "mission_id", "task_id", "run_id", "session_id", "device_id", "approved_by",
            "approved_at", "scope", "capabilities", "target_ids", "max_actions", "expires_at",
            "policy_version",
        }, "LocalPcCapabilityGrant"),
        (LOCAL_PC_ACCESS_REQUEST_V2_SCHEMA_PATH, {
            "schema_version", "request_id", "request_sha256", "task_spec_sha256", "mission_id",
            "task_id", "run_id", "session_id", "device_id", "requested_at", "expires_at",
            "capability", "target", "execution_profile", "requested_scope", "action_preview",
            "risk_disclosure", "idempotency_key", "user_visible_session",
        }, "LocalPcAccessRequestV2"),
        (LOCAL_PC_CAPABILITY_GRANT_V2_SCHEMA_PATH, {
            "schema_version", "grant_id", "request_id", "request_sha256", "task_spec_sha256",
            "mission_id", "task_id", "run_id", "session_id", "device_id", "approved_by",
            "approved_at", "scope", "execution_profile", "capabilities", "target_ids",
            "max_actions", "expires_at", "policy_version", "risk_acknowledged",
            "administrator_privileges_allowed",
        }, "LocalPcCapabilityGrantV2"),
        (PARTICIPATION_CONSENT_SCHEMA_PATH, {
            "schema_version", "consent_id", "tenant_id", "subject_id", "actor_id", "schedule",
            "purpose", "data_categories", "recipient_scopes", "state", "affirmative_action",
            "agreement_version", "policy_version", "granted_at", "withdrawal",
        }, "ParticipationConsent"),
        (EVALUATION_POLICY_SCHEMA_PATH, {
            "schema_version", "deterministic_checks_required", "evaluator_is_process_not_model",
            "second_llm_required", "independent_llm_review", "llm_unavailable_state",
            "llm_unavailable_blocks_worker_continuation", "evaluator_cannot_write_worker_worktree",
            "evaluator_must_use_clean_snapshot_and_immutable_patch_bundle", "required_verdicts",
            "high_consequence_human_approval_required",
        }, "EvaluationPolicy"),
        (ACCELERATOR_BACKEND_PROFILE_SCHEMA_PATH, {
            "schema_version", "backend_id", "vendor", "device_model", "architecture",
            "physical_gpu_count", "driver_version", "runtime_name", "runtime_version",
            "framework_name", "framework_version", "kernel_profile", "model_compatibility_verdict",
            "runtime_image_digest", "source_sha256", "qualification_state",
        }, "AcceleratorBackendProfile"),
        (RESOURCE_CONTRIBUTION_OFFER_SCHEMA_PATH, {
            "schema_version", "offer_id", "subject_id", "device_id", "state", "resource_types",
            "limits", "allowed_workload_classes", "schedule", "network_policy", "compensation",
            "consent_ids", "created_at", "expires_at", "policy_version",
        }, "ResourceContributionOffer"),
        (INTENT_RECONCILIATION_RECEIPT_SCHEMA_PATH, {
            "schema_version", "receipt_id", "mission_id", "run_id", "source_records", "items",
            "correlations", "coverage", "reviewer", "created_at", "policy_version",
        }, "IntentReconciliationReceipt"),
        (PROVIDER_ROUTE_POLICY_SCHEMA_PATH, {
            "schema_version", "provider_id", "integration_kind", "official_integration",
            "model_id", "data_use_policy", "quota_state", "experimental", "policy_checked_at",
            "policy_source",
        }, "ProviderRoutePolicy"),
        (AGENT_LOOP_EXTENSION_SCHEMA_PATH, {
            "schema_version", "request_id", "mission_id", "task_id", "run_id", "attempt_id",
            "task_spec_sha256", "requested_delta", "consumed", "remaining",
            "progress_evidence_refs", "checkpoint_artifact_id", "strategies_attempted",
            "reason", "risk_tier", "side_effect_summary", "rollback_plan", "approval_mode",
        }, "AgentLoopBudgetExtensionRequest"),
        (AGENT_LOOP_POLICY_SCHEMA_PATH, {
            "schema_version", "max_agent_steps", "max_model_calls", "max_tool_calls",
            "max_retries", "max_child_tasks", "max_recursion_depth", "max_wall_seconds",
            "max_new_tokens_per_call", "model_request_timeout_seconds", "tool_timeout_seconds",
            "repeated_action_limit", "no_progress_window", "retry_only_idempotent_tools",
            "pause_on_stagnation", "propagate_stop", "on_limit",
        }, "AgentLoopPolicy"),
        (TASK_SPEC_SCHEMA_PATH, {
            "schema_version", "mission_id", "task_id", "owner_role_id", "objective",
            "base", "dependencies", "context", "ownership", "execution", "budget",
            "acceptance", "outputs", "decision_policy",
        }, "TaskSpec"),
        (EVENT_ENVELOPE_SCHEMA_PATH, {
            "schema_version", "event_id", "sequence", "event_type", "occurred_at", "received_at",
            "mission_id", "producer", "idempotency_key", "payload",
        }, "EventEnvelope"),

    ):
        require(schema_path.is_file(), f"{label} JSON Schema is missing")
        try:
            schema = json.loads(schema_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise ValidationError(f"invalid {label} schema JSON: {exc}") from exc
        require(schema.get("$schema") == "https://json-schema.org/draft/2020-12/schema",
                f"{label} must use JSON Schema 2020-12")
        require(schema.get("type") == "object" and schema.get("additionalProperties") is False,
                f"{label} must be a closed object schema")
        require(required_fields.issubset(set(schema.get("required", []))),
                f"{label} schema is missing required fields")

    require("W1-12" in task_by_id["W1-01"].get("dependencies", []),
            "Mission API/device dispatch must wait for immutable TaskSpec compilation")
    require("W2-08" not in task_by_id["W2-05"].get("dependencies", []),
            "core cloud Agent Inspector must not wait for optional Local PC Agent qualification")
    internet_task = task_by_id["W3-01"]
    require("W2-08" not in internet_task.get("dependencies", [])
            and set(internet_task.get("dependencies", [])) >= {"W1-02", "W1-11", "W2-01", "W2-05"}
            and bool(internet_task.get("paths"))
            and bool(internet_task.get("acceptance"))
            and any("internet / research tab" in item.lower() for item in internet_task.get("acceptance", []))
            and any("untrusted evidence" in item.lower() for item in internet_task.get("acceptance", [])),
            "cloud Internet Research Tab must be executable without local PC pairing and preserve source trust/provenance")
    require("W2-09" in task_by_id["W4-01"].get("dependencies", [])
            and "W2-09" in task_by_id["W4-04"].get("dependencies", []),
            "inference admission and goodput qualification must depend on bounded agent loops")
    candidate_audit_task = task_by_id.get("W4-05")
    require(candidate_audit_task is not None
            and candidate_audit_task.get("owner") == "M1-007",
            "W4-05 no-spend Inkling candidate source audit is required and must be owned by M1-007")
    require(bool(candidate_audit_task.get("paths"))
            and bool(candidate_audit_task.get("acceptance"))
            and candidate_audit_task.get("budget_profile") == "NO_SPEND_METADATA_ONLY",
            "W4-05 must have owned paths, acceptance and a strict no-spend metadata-only budget")
    require(bool(candidate_audit_task.get("required_artifacts"))
            and bool(candidate_audit_task.get("interfaces"))
            and bool(candidate_audit_task.get("non_goals")),
            "W4-05 must declare audit receipts, interfaces and non-goals")
    require("W4-05" in task_by_id["W4-02"].get("dependencies", [])
            and "W4-05" in task_by_id["W4-03"].get("dependencies", [])
            and "W4-05" in task_by_id["W4-04"].get("dependencies", []),
            "no-spend candidate source audit must gate hardware launch, model qualification and benchmark")
    require(any("do not download 29gb" in item.lower()
                or "must not download checkpoint weights" in item.lower()
                for item in candidate_audit_task.get("acceptance", [])),
            "W4-05 must prohibit model weight downloads during no-spend audit")

    w4_03_text = "\\n".join(task_by_id["W4-03"].get("acceptance", [])).lower()
    require("stock upstream vllm rocm remains blocked" in w4_03_text,
            "stock Inkling 2 Mini ROCm lane must remain explicitly blocked")
    experimental_candidate = model_policy.get("experimental_mi300x_candidate", {})
    require(experimental_candidate.get("status")
            == "EXPERIMENTAL_CANDIDATE_PENDING_FULL_PIN_AND_REPRODUCTION",
            "Seekr MI300X candidate must remain experimental until fully pinned and reproduced")
    require(experimental_candidate.get("published_runtime_commit_prefix") == "391877c0f3",
            "Seekr candidate must pin the currently published short commit as an unresolved source identity")
    require("full 40-character commit" in w4_03_text
            and "full immutable model revision" in w4_03_text
            and "independent reproduction" in w4_03_text,
            "W4-03 must require a full serving-source commit, immutable model revision and independent reproduction")
    require(any("third-party claims" in item.lower() or "third_party_claim" in item.lower()
                for item in task_by_id["W4-03"].get("acceptance", [])),
            "published Seekr throughput figures must remain third-party claims")
    w4_03 = task_by_id["W4-03"]
    require(any("experimental_run_authorized_pending_reproduction" in item.lower()
                for item in w4_03.get("acceptance", []))
            and any("do not require the one-hour sustained run" in item.lower()
                    for item in w4_03.get("acceptance", [])),
            "W4-03 must allow a bounded experimental smoke before full reproduction/promotion")
    w4_04 = task_by_id["W4-04"]
    require("W2-06" not in w4_04.get("dependencies", [])
            and any("do not wait for w2-06" in item.lower()
                    for item in w4_04.get("acceptance", []))
            and any("end-to-end committed output tokens/s" in item.lower()
                    for item in w4_04.get("acceptance", []))
            and any("power-off alone is not accepted" in item.lower()
                    for item in w4_04.get("acceptance", [])),
            "W4-04 must start raw GPU baseline before swarm, separate token metrics and verify destroy")
    w4_08 = task_by_id.get("W4-08")
    require(w4_08 is not None
            and set(w4_08.get("dependencies", [])) >= {"W2-09", "W4-03", "W4-04", "W4-07"}
            and any("do not wait for w2-06" in item.lower()
                    for item in w4_08.get("acceptance", []))
            and any("one material variable per experiment" in item.lower()
                    for item in w4_08.get("acceptance", [])),
            "W4-08 must implement the continuous matched inference optimisation loop")
    require(experimental_candidate.get("full_runtime_commit_required") is True
            and experimental_candidate.get("full_model_revision_and_all_file_sha256_required") is True
            and experimental_candidate.get("independent_reproduction_required") is True
            and experimental_candidate.get("default_compatibility_resolver_must_stay_blocked_until_qualification") is True
            and experimental_candidate.get("spend_approval_required_before_model_download_or_gpu_launch") is True,
            "Seekr candidate must require full source/model pins, independent reproduction and explicit spend approval")
    pilot = model_policy.get("pilot_loop_defaults")
    require(isinstance(pilot, dict), "finite Inkling outer-loop pilot defaults are required")
    finite_defaults = {
        "max_agent_steps": 8, "max_model_calls": 12, "max_tool_calls": 20,
        "max_retries": 2, "max_child_tasks": 0, "max_recursion_depth": 0,
        "max_new_tokens_per_call": 4096, "max_wall_seconds": 900,
        "model_request_timeout_seconds": 120, "tool_timeout_seconds": 120,
        "repeated_action_limit": 2, "no_progress_window": 2,
    }
    for key, expected in finite_defaults.items():
        require(pilot.get(key) == expected,
                f"Inkling pilot loop default {key} must remain finite and bounded")
    require(pilot.get("same_profile_retry_after_stall") is False
            and pilot.get("pause_on_stagnation") is True
            and pilot.get("retry_only_idempotent_tools") is True
            and pilot.get("propagate_stop") is True,
            "stagnation must checkpoint/pause; same-profile unchanged-state retry is forbidden")

    task_spec_schema = json.loads(TASK_SPEC_SCHEMA_PATH.read_text(encoding="utf-8"))
    execution_schema = task_spec_schema.get("properties", {}).get("execution", {})
    require("loop_policy" in execution_schema.get("required", []),
            "every dispatched TaskSpec must require finite execution.loop_policy")
    require(execution_schema.get("properties", {}).get("loop_policy", {}).get("$ref")
            == "agent_loop_policy.schema.json",
            "TaskSpec execution.loop_policy must resolve to the canonical AgentLoopPolicy schema")

    require(set(local_pc_task.get("paths", [])) >= {
        "src/inference_factory/local_pc",
        "tests/local_pc",
        "docs/mission/DIRECT_LOCAL_PC_AGENT_NO_EXTENSION_2026-12-04.md",
        "schemas/local_pc_access_request.schema.json",
        "schemas/local_pc_capability_grant.schema.json",
        "schemas/local_pc_access_request_v2.schema.json",
        "schemas/local_pc_capability_grant_v2.schema.json",
    }, "W2-08 must own the standalone PC agent and v1/v2 request/grant contracts")
    require(any("in-tab approval card" in item.lower() for item in local_pc_task.get("acceptance", [])),
            "W2-08 must require the in-tab device approval card")

    loop_task = task_by_id.get("W2-09")
    require(loop_task is not None and loop_task.get("owner") == "M1-000",
            "W2-09 Agent Runaway / Loop Governor is required and owned by the control plane")
    require(set(loop_task.get("dependencies", [])) >= {"W1-09", "W1-12", "W2-01"},
            "W2-09 must depend on worker events, TaskSpec and canonical runtime")
    require(bool(loop_task.get("paths")) and bool(loop_task.get("acceptance"))
            and bool(loop_task.get("required_artifacts")),
            "W2-09 must declare implementation paths, acceptance and qualification artifacts")
    require(any("fixed three-pass" in item.lower() or "looped-transformer architecture" in item.lower()
                for item in loop_task.get("acceptance", [])),
            "W2-09 must distinguish model internal loops from outer agent loops")

    history_task = task_by_id.get("W2-02")
    require(history_task is not None and history_task.get("owner") == "M1-001",
            "W2-02 private history importer is required and must be owned by M1-001")
    require(set(history_task.get("dependencies", [])) >= {"W1-02"},
            "W2-02 history importer must wait for durable source storage")
    require(set(history_task.get("paths", [])) >= {
        "src/inference_factory/history_ingest",
        "tests/history_ingest",
        "schemas/history_import_receipt.schema.json",
    }, "W2-02 must own resumable source ingestion and import receipt contracts")
    for field in ("acceptance", "required_artifacts", "interfaces", "budget_profile", "risk_tier", "non_goals"):
        require(bool(history_task.get(field)), f"W2-02 must declare {field}")
    require(any("private object storage" in item.lower() and "sha-256" in item.lower()
                for item in history_task.get("acceptance", [])),
            "W2-02 must preserve original archive bytes in private storage keyed by SHA-256")
    require(any("COMPLETE" in item and "UNKNOWN_SCOPE" in item
                for item in history_task.get("acceptance", [])),
            "W2-02 must require exact coverage receipts before a COMPLETE status")
    require(any("never deletes a distinct original message occurrence" in item
                for item in history_task.get("acceptance", [])),
            "W2-02 must preserve original message occurrences during semantic deduplication")
    decision_task = task_by_id.get("W2-07")
    require(decision_task is not None, "W2-07 Artifact/Decision outcome runtime task is required")
    require(bool(decision_task.get("paths")) and bool(decision_task.get("acceptance")),
            "W2-07 must declare owned paths and runtime acceptance criteria")
    for field in ("required_artifacts", "interfaces", "budget_profile", "risk_tier", "non_goals"):
        require(field in decision_task and decision_task[field], f"W2-07 must declare {field}")
    require(set(decision_task.get("dependencies", [])) >= {
        "W1-02", "W1-12", "W2-03", "W2-06"
    }, "W2-07 must depend on storage, TaskSpec, context retrieval and independent evaluation")
    promotion_task = task_by_id.get("W6-03")
    require(promotion_task is not None and "W2-07" in promotion_task.get("dependencies", []),
            "function/skill promotion must depend on the validated DecisionReceipt runtime")


    reconciliation_task = task_by_id.get("W2-10")
    delivery_backlog_task = task_by_id.get("W2-12")
    ram_admission_task = task_by_id.get("W2-13")
    hierarchical_admission_task = task_by_id.get("W2-14")
    provider_task = task_by_id.get("W4-06")
    consent_task = task_by_id.get("W6-04")
    resources_task = task_by_id.get("W6-05")
    training_task = task_by_id.get("W6-06")
    for task_id, task in (("W2-10", reconciliation_task), ("W2-12", delivery_backlog_task),
                          ("W2-13", ram_admission_task), ("W2-14", hierarchical_admission_task),
                          ("W4-06", provider_task), ("W6-04", consent_task),
                          ("W6-05", resources_task), ("W6-06", training_task)):
        require(task is not None, f"new mission task missing: {task_id}")
        require(bool(task.get("paths")) and bool(task.get("acceptance")),
                f"{task_id} must declare paths and acceptance")
        for field in ("required_artifacts", "interfaces", "budget_profile", "risk_tier", "non_goals"):
            require(bool(task.get(field)), f"{task_id} must declare {field}")
    require(set(reconciliation_task.get("dependencies", [])) >= {"W2-02", "W2-03", "W2-04", "W2-07"},
            "W2-10 must wait for import, retrieval, repo/function graph and outcome evidence")
    require(set(provider_task.get("dependencies", [])) >= {"W4-01", "W2-09", "W0-06"},
            "W4-06 must depend on inference admission, finite outer loops and security audit")
    require(set(consent_task.get("dependencies", [])) >= {"W1-15", "W1-04", "W2-05"},
            "W6-04 consent settings UI must consume the canonical W1-15 registry")
    require("schemas/participation_consent.schema.json" not in consent_task.get("paths", [])
            and "src/inference_factory/consent" not in consent_task.get("paths", []),
            "W6-04 must not create a duplicate consent schema, registry or service")
    require(set(resources_task.get("dependencies", [])) >= {"W1-15", "W4-01", "W2-08", "W1-09", "W2-13"},
            "W6-05 must consume the canonical consent, inference, local-agent, event and node-RAM reservation foundations")
    require(set(delivery_backlog_task.get("dependencies", [])) >= {"W2-10", "W2-04", "W2-07", "W2-11"},
            "W2-12 must wait for intent reconciliation, RepoIntel, outcome receipts and deterministic evaluation")
    require(delivery_backlog_task.get("owner") == "M1-002"
            and any("assistant" in item.lower() and "evidence" in item.lower()
                    for item in delivery_backlog_task.get("acceptance", [])),
            "W2-12 must prevent assistant self-certification and require delivery evidence")
    require(set(ram_admission_task.get("dependencies", [])) >= {"W2-01", "W1-09", "W1-15"}
            and ram_admission_task.get("owner") == "M1-007",
            "W2-13 must bind RAM allocation to canonical claims, telemetry and resource consent")
    require(any("one physical node" in item.lower() for item in ram_admission_task.get("acceptance", []))
            and any("atomically" in item.lower() for item in ram_admission_task.get("acceptance", [])),
            "W2-13 must enforce node-local RAM and atomic reservation semantics")
    require(set(hierarchical_admission_task.get("dependencies", [])) >= {"W2-01", "W2-11", "W2-12"}
            and hierarchical_admission_task.get("owner") == "M1-000",
            "W2-14 must build on the canonical scheduler, evaluator and next-action projection")
    require(any("1000" in item and "backlog" in item.lower() for item in hierarchical_admission_task.get("acceptance", []))
            and any("event" in item.lower() and "polling" in item.lower()
                    for item in hierarchical_admission_task.get("acceptance", [])),
            "W2-14 must keep large backlogs lazy and avoid LLM polling")
    require(set(training_task.get("dependencies", [])) >= {"W1-15", "W2-02", "W5-02"},
            "W6-06 must depend on the canonical consent registry, source import and media ingestion")
    require(any("training consent" in item.lower() and "experimental" in item.lower()
                for item in provider_task.get("acceptance", [])),
            "provider routing must separate experimental inference from training consent")
    require(any("unknown" in item.lower() and "private user content" in item.lower()
                for item in provider_task.get("acceptance", [])),
            "unknown provider data-use policy must block private payloads")
    require(any("RAM is reserved" in item for item in resources_task.get("acceptance", [])),
            "resource contribution must distinguish per-node RAM from network-pool claims")
    require("W2-13" in resources_task.get("dependencies", []),
            "resource contribution must use the node-local RAM reservation foundation")

    profiles = model_policy.get("loop_profiles", {})
    require(set(profiles) >= {"QUICK", "SMOKE", "BALANCED", "DEEP", "EXPERIMENTAL"},
            "task-aware loop profiles QUICK/SMOKE/BALANCED/DEEP/EXPERIMENTAL are required")
    require(model_policy.get("default_profile_for_general_tasks") == "BALANCED",
            "general task default must not inherit the conservative smoke-test envelope")
    profile_policy = model_policy.get("loop_profile_policy", {})
    require(profile_policy.get("finite_limits_required") is True
            and profile_policy.get("worker_can_raise_own_limits") is False
            and profile_policy.get("extension_requires_checkpoint_and_user_approval") is True
            and profile_policy.get("novelty_or_complexity_alone_must_not_block") is True,
            "finite task-aware profiles and user-approved extension must be explicit")


    evaluation_policy = manifest["evaluation_policy"]
    require(evaluation_policy.get("deterministic_checks_required") is True
            and evaluation_policy.get("evaluator_is_process_not_model") is True
            and evaluation_policy.get("second_llm_required") is False
            and evaluation_policy.get("independent_llm_review") == "OPTIONAL"
            and evaluation_policy.get("llm_unavailable_blocks_worker_continuation") is False
            and evaluation_policy.get("evaluator_cannot_write_worker_worktree") is True
            and evaluation_policy.get("evaluator_must_use_clean_snapshot_and_immutable_patch_bundle") is True
            and evaluation_policy.get("agent_is_not_disqualified_only_because_another_llm_is_unavailable") is True,
            "evaluation must be deterministic-first and must not require a second LLM")
    require("LLM_REVIEW_SKIPPED_UNAVAILABLE" in evaluation_policy.get("llm_unavailable_state", ""),
            "optional LLM reviewer unavailability must have a distinct non-failing state")

    architecture_policy = manifest["architecture_review_policy"]
    require(architecture_policy.get("type2_review_required_for_architecture_and_high_impact_changes") is True
            and architecture_policy.get("second_llm_required") is False
            and architecture_policy.get("optional_cross_model_challenge") is True,
            "Type-2 architecture review must not require a second LLM")
    require(architecture_policy.get("no_hidden_chain_of_thought_storage") is True,
            "architecture review may persist evidence and short rationale, not hidden chain-of-thought")

    durability = manifest["durability_policy"]
    require(durability.get("control_plane_independent_of_compute_instances") is True
            and durability.get("browser_tab_is_source_of_truth") is False
            and durability.get("gpu_instance_is_ephemeral_worker") is True
            and durability.get("persistent_state_outlives_gpu_instance") is True
            and durability.get("tab_restore_uses_authenticated_snapshot_and_cursor_replay") is True
            and durability.get("no_automatic_gpu_reprovision_on_tab_reload") is True,
            "Tab state must survive GPU instance destruction via external durable storage")
    resume_policy = durability.get("cross_instance_resume", {})
    require(resume_policy.get("logical_run_id_preserved_across_attempts") is True
            and resume_policy.get("new_attempt_and_session_id_required") is True
            and resume_policy.get("fencing_token_increment_required") is True
            and resume_policy.get("restore_from_last_verified_external_checkpoint") is True
            and resume_policy.get("kv_cache_transfer_required") is False
            and resume_policy.get("auto_failover_requires_enabled_owner_approved_policy") is True
            and resume_policy.get("default_auto_failover") is False
            and resume_policy.get("tab_reload_can_trigger_failover") is False,
            "replacement-instance resume must preserve logical run, fence old attempt and require pre-approved failover")
    require(set(durability.get("teardown_sequence", [])) >= {
        "FLUSH_EVENT_OUTBOX", "UPLOAD_CHECKPOINTS_AND_ARTIFACTS",
        "VERIFY_OBJECT_HASHES_AND_ACL", "TERMINATE_INSTANCE", "VERIFY_DESTROY_AND_BILLING_STATE"
    }, "GPU teardown must flush and verify durable state before destroy")
    intelligence = model_policy.get("official_intelligence_baseline", {})
    require(intelligence.get("model_id") == "thinkingmachines/Inkling-2-Mini"
            and intelligence.get("license") == "Apache-2.0"
            and bool(intelligence.get("knowledge_cutoff"))
            and intelligence.get("model_revision_policy", "").startswith("RESOLVE_AND_PIN_FULL_IMMUTABLE_REVISION")
            and intelligence.get("model_is_agent_harness") is False
            and intelligence.get("project_reproduction_required") is True,
            "official Inkling intelligence source, knowledge cutoff and immutable revision rule are required")
    require("INTERNET_RESEARCH_TAB" in intelligence.get("external_intelligence_requirements", []),
            "live Internet research must complement the model's training knowledge")

    editor_policy = manifest["editor_runtime_policy"]
    require(editor_policy.get("first_tab_editor") == "EMBEDDED_MONACO_PLUS_WORKSPACE_API"
            and editor_policy.get("no_full_vscode_fork_required_for_first_mvp") is True
            and editor_policy.get("no_agent_control_authority_from_editor") is True,
            "first workbench must be a small editor over the authenticated workspace API")

    accelerator_policy = manifest["accelerator_backend_policy"]
    for key in ("one_physical_gpu_per_initial_qualification",
                "backend_selected_from_hardware_fingerprint",
                "backend_builds_and_kernels_pinned_separately",
                "common_inference_api_does_not_claim_universal_kernel_compatibility",
                "hip_and_hipify_are_porting_tools_not_drop_in_cuda_replacement",
                "silent_model_or_gpu_substitution"):
        expected = False if key == "silent_model_or_gpu_substitution" else True
        require(accelerator_policy.get(key) is expected,
                f"accelerator portability policy requires {key}")

    execution_model = manifest["execution_model"]
    require(execution_model.get("mode") == "CONTINUOUS_PARALLEL_CLOSED_LOOP"
            and execution_model.get("global_stage_barriers") is False
            and execution_model.get("gpu_baseline_waits_for_two_worker_swarm") is False
            and execution_model.get("agent_coding_track_waits_for_gpu_baseline") is False
            and execution_model.get("no_second_llm_required") is True
            and "NOT_GLOBAL_SERIAL_PHASES" in execution_model.get("wave_semantics", ""),
            "execution model must use parallel local gates; W0-W6 are not global serial phases")
    workstreams = manifest["parallel_workstreams"]
    workstream_ids = unique_ids(workstreams, "id", "parallel workstreams")
    required_workstreams = {
        "CONTROL_PLANE_DURABILITY_AND_STOP",
        "MODEL_RUNTIME_AND_BACKEND_DISCOVERY",
        "EARLY_GPU_BASELINE_AND_OPTIMISATION",
        "AGENT_CODING_GOODPUT",
        "COMMAND_CENTER_AND_WORKBENCH",
        "MEMORY_CONSENT_AND_ECOSYSTEM",
    }
    require(required_workstreams.issubset(workstream_ids),
            "mission must define the six concurrent workstreams")
    for workstream in workstreams:
        require(workstream.get("mode") == "PARALLEL_WITH_LOCAL_GATES",
                f"{workstream.get('id')} must use local task gates, not global stage barriers")
        require(set(workstream.get("tasks", [])).issubset(set(task_by_id)),
                f"{workstream.get('id')} references an unknown task")

    task_checks = {
        "W0-07": {"W0-01", "W0-02", "W0-03", "W0-04", "W0-05", "W0-06"},
        "W1-16": {"W1-02", "W1-09", "W1-10", "W1-11", "W1-13"},
        "W2-11": {"W1-05", "W1-14", "W2-01"},
        "W4-07": {"W0-04", "W0-06"},
        "W4-08": {"W2-09", "W4-03", "W4-04", "W4-07"},
        "W2-12": {"W2-10", "W2-04", "W2-07", "W2-11"},
        "W2-13": {"W2-01", "W1-09", "W1-15"},
        "W2-14": {"W2-01", "W2-11", "W2-12"},
    }
    for task_id, dependencies in task_checks.items():
        new_task = task_by_id.get(task_id)
        require(new_task is not None, f"required architecture/qualification task missing: {task_id}")
        require(set(new_task.get("dependencies", [])) >= dependencies,
                f"{task_id} has incomplete dependency closure")
        require(bool(new_task.get("paths")) and bool(new_task.get("acceptance")),
                f"{task_id} must have owned paths and measurable acceptance")
        for field in ("required_artifacts", "interfaces", "budget_profile", "risk_tier", "non_goals"):
            require(bool(new_task.get(field)), f"{task_id} must declare {field}")
    require("W2-11" in task_by_id["W2-06"].get("dependencies", [])
            and any("no second llm" in item.lower() for item in task_by_id["W2-06"].get("acceptance", [])),
            "two-worker swarm qualification must run without a second LLM")
    require("W2-11" in task_by_id["W2-07"].get("dependencies", []),
            "Outcome runtime must consume the deterministic-first evaluation plane")
    require("W2-08" not in task_by_id["W2-05"].get("dependencies", []),
            "Agent Floor/Inspector MVP must not depend on optional local PC pairing")
    require(set(task_by_id["W4-02"].get("dependencies", [])) >= {"W1-02", "W1-09", "W1-10", "W4-05", "W4-07"}
            and "W1-16" not in task_by_id["W4-02"].get("dependencies", []),
            "first GPU lifecycle requires minimum durable storage/process STOP, not full Tab recovery")


    type2_task = task_by_id.get("W0-07")
    durable_task = task_by_id.get("W1-16")
    evaluator_task = task_by_id.get("W2-11")
    backend_task = task_by_id.get("W4-07")
    for task_id, task in (("W0-07", type2_task), ("W1-16", durable_task),
                          ("W2-11", evaluator_task), ("W4-07", backend_task)):
        require(task is not None, f"required architecture/MVP task missing: {task_id}")
        require(bool(task.get("paths")) and bool(task.get("acceptance")),
                f"{task_id} must declare owned paths and measurable acceptance")
        for field in ("required_artifacts", "interfaces", "budget_profile", "risk_tier", "non_goals"):
            require(bool(task.get(field)), f"{task_id} must declare {field}")
    require(type2_task.get("owner") == "M1-000"
            and set(type2_task.get("dependencies", [])) >= {
                "W0-01", "W0-02", "W0-03", "W0-04", "W0-05", "W0-06"
            }, "W0-07 must synthesise all source/interface/security audits")
    require("W1-02" in durable_task.get("dependencies", [])
            and any("GPU instance" in item and "does not delete" in item
                    for item in durable_task.get("acceptance", []))
            and any("same mission_id/task_id/logical_run_id" in item
                    for item in durable_task.get("acceptance", []))
            and any("kv cache" in item.lower() and "not" in item.lower()
                    for item in durable_task.get("acceptance", []))
            and any("compute_failover_policy.schema.json" in item
                    for item in durable_task.get("paths", [])),
            "W1-16 must restore the same logical run on a new instance from portable verified checkpoints")
    require(set(evaluator_task.get("dependencies", [])) >= {"W1-05", "W1-14", "W2-01"}
            and any("no second llm" in item.lower()
                    for item in evaluator_task.get("acceptance", [])),
            "W2-11 must supply deterministic-first evaluator without a second LLM")
    require(set(backend_task.get("dependencies", [])) >= {"W0-04", "W0-06"},
            "W4-07 must qualify vendor backend portability from hardware/security evidence without waiting for router/UI")
    require("W2-11" in task_by_id["W2-06"].get("dependencies", [])
            and any("no second llm" in item.lower()
                    for item in task_by_id["W2-06"].get("acceptance", [])),
            "swarm MVP must be qualified without a mandatory second LLM")
    require("W2-11" in task_by_id["W2-07"].get("dependencies", []),
            "Outcome Factory must use the deterministic-first evaluation plane")
    require("W2-08" not in task_by_id["W2-05"].get("dependencies", []),
            "cloud Agent Inspector must not wait for optional local PC pairing")
    require("W2-08" not in task_by_id["W3-01"].get("dependencies", [])
            and set(task_by_id["W3-01"].get("dependencies", [])) >= {"W1-02", "W1-11", "W2-01", "W2-05"},
            "cloud Internet Research Tab must not be blocked by optional Windows Local PC Agent")
    require(set(task_by_id["W4-02"].get("dependencies", [])) >= {"W1-02", "W1-09", "W1-10", "W4-05", "W4-07"}
            and "W1-16" not in task_by_id["W4-02"].get("dependencies", []),
            "GPU lifecycle must use minimum durable event/storage/process STOP gates, not full Tab completion")


    telemetry_task = task_by_id.get("W1-17")
    context_relay_task = task_by_id.get("W2-17")
    github_relay_task = task_by_id.get("W2-18")
    for task_id, task in (("W1-17", telemetry_task), ("W2-17", context_relay_task),
                          ("W2-18", github_relay_task)):
        require(task is not None, f"required Eye/context/GitHub relay task missing: {task_id}")
        require(bool(task.get("paths")) and bool(task.get("acceptance")),
                f"{task_id} must declare owned paths and measurable acceptance")
        for field in ("required_artifacts", "interfaces", "budget_profile", "risk_tier", "non_goals"):
            require(bool(task.get(field)), f"{task_id} must declare {field}")
    require(set(telemetry_task.get("dependencies", [])) >= {"W1-09", "W1-11", "W1-13", "W1-14"},
            "W1-17 telemetry must use event instrumentation, read API and qualified Agent Floor")
    require(set(context_relay_task.get("dependencies", [])) >= {"W1-02", "W1-03", "W1-11", "W1-13", "W2-03", "W2-07"},
            "W2-17 context relay must reuse the canonical storage, retrieval, observation and outcome owners")
    require(any("PICKED_UP" in item and "APPLIED" in item
                for item in context_relay_task.get("acceptance", []))
            and any("near-duplicates" in item.lower() and "never" in item.lower()
                    for item in context_relay_task.get("acceptance", [])),
            "W2-17 must distinguish pickup from applied and never auto-merge near duplicates")
    require(set(github_relay_task.get("dependencies", [])) >= {"W1-01", "W1-02", "W1-11", "W1-13", "W2-05", "W2-07", "W2-17"},
            "W2-18 GitHub relay must use authenticated API, canonical events, Eye and ReviewBundle")
    require(any("per-heartbeat" in item.lower() and "token" in item.lower()
                for item in github_relay_task.get("acceptance", [])),
            "W2-18 must keep high-frequency telemetry out of GitHub")
    require(any("aggregate output tokens per second" in item.lower()
                for item in task_by_id["W2-05"].get("acceptance", [])),
            "W2-05 Eye UI must define aggregate tokens/sec and avoid misleading rate sums")


    continuity_task = task_by_id.get("W2-19")
    egress_task = task_by_id.get("W3-07")
    for task_id, task in (("W2-19", continuity_task), ("W3-07", egress_task)):
        require(task is not None, f"required continuity/egress task missing: {task_id}")
        require(bool(task.get("paths")) and bool(task.get("acceptance")),
                f"{task_id} must declare owned paths and measurable acceptance")
        for field in ("required_artifacts", "interfaces", "budget_profile", "risk_tier", "non_goals"):
            require(bool(task.get(field)), f"{task_id} must declare {field}")
    require(set(continuity_task.get("dependencies", [])) >= {"W1-02", "W1-03", "W1-11", "W1-13", "W2-03"},
            "W2-19 continuity runtime must depend on durable sources, context retrieval and observer cursors")
    require(any("same visible thread" in item.lower() and "new-chat" in item.lower()
                for item in continuity_task.get("acceptance", []))
            and any("original messages" in item.lower() and "never" in item.lower()
                    for item in continuity_task.get("acceptance", [])),
            "W2-19 must keep one visible thread and immutable original messages across internal segments")
    require(set(egress_task.get("dependencies", [])) >= {"W3-01", "W3-03", "W3-04", "W2-14", "W1-15"},
            "W3-07 shared egress broker must depend on browser, integration, security, admission and consent contracts")
    require(any("residential ip" in item.lower() and "false" in item.lower()
                for item in egress_task.get("acceptance", []))
            and any("Retry-After" in item for item in egress_task.get("acceptance", []))
            and any("proxy" in item.lower() and "never" in item.lower()
                    for item in egress_task.get("acceptance", [])),
            "W3-07 must isolate residential egress and enforce respectful block/backoff behavior")
    require("schemas/conversation_segment_manifest.schema.json" in continuity_task.get("paths", [])
            and "schemas/web_egress_policy.schema.json" in egress_task.get("paths", []),
            "continuity and egress tasks must own their strict policy schemas")


    ide_runtime_task = task_by_id.get("W3-10")
    require(ide_runtime_task is not None, "W3-10 open-source IDE/harness qualification task is missing")
    require(set(ide_runtime_task.get("dependencies", [])) >= {"W3-02", "W3-03", "W3-04", "W2-20"},
            "W3-10 must use workbench, integration, security and self-optimization evidence")
    require(bool(ide_runtime_task.get("acceptance")) and bool(ide_runtime_task.get("required_artifacts")),
            "W3-10 must declare benchmark acceptance and adoption decision evidence")
    require(any("Cloudroom" in item and "TaskSpec" in item for item in ide_runtime_task.get("acceptance", []))
            and any("BB" in item and "unauthenticated" in item.lower()
                    for item in ide_runtime_task.get("acceptance", []))
            and any("independent" in item.lower() and "DecisionReceipt" in item
                    for item in ide_runtime_task.get("acceptance", [])),
            "W3-10 must test Miniature authority, BB remote API boundary and independent adoption decision")
    editor_policy = manifest.get("editor_runtime_policy", {})
    require(editor_policy.get("candidate_open_source_agent_ide") == "https://github.com/get-bb/bb"
            and editor_policy.get("candidate_harness_runtime") == "https://github.com/davidondrej/cloudroom-core"
            and editor_policy.get("miniature_remains_control_plane_authority") is True
            and editor_policy.get("no_production_adoption_before_w310_decision_receipt") is True,
            "editor policy must record BB/Cloudroom candidates without delegating Miniature control plane")
    require(editor_policy.get("bb_remote_unauthenticated_dev_mode_allowed") is False
            and editor_policy.get("cloudroom_public_funnel_allowed") is False
            and editor_policy.get("cloudroom_harness_requires_miniature_task_spec_and_capability_grant") is True,
            "BB/Cloudroom integration must preserve remote API and capability security boundaries")


    optimization_task = task_by_id.get("W2-20")
    telegram_task = task_by_id.get("W3-09")
    format_task = task_by_id.get("W5-04")
    residential_gate_task = task_by_id.get("W6-17")
    for task_id, task in (("W2-20", optimization_task), ("W3-09", telegram_task),
                          ("W5-04", format_task), ("W6-17", residential_gate_task)):
        require(task is not None, f"required self-optimization/Telegram/format/egress gate task missing: {task_id}")
        require(bool(task.get("paths")) and bool(task.get("acceptance")),
                f"{task_id} must declare owned paths and measurable acceptance")
        for field in ("required_artifacts", "interfaces", "budget_profile", "risk_tier", "non_goals"):
            require(bool(task.get(field)), f"{task_id} must declare {field}")
    require(set(optimization_task.get("dependencies", [])) >= {"W1-09", "W1-13", "W1-17", "W2-12", "W2-14", "W2-15"}
            and "M1-009" in role_ids,
            "W2-20 self-optimization must reuse canonical telemetry/admission and the Swarm Observer role")
    require(any("one-variable" in item.lower() for item in optimization_task.get("acceptance", []))
            and any("cannot raise their own" in item.lower() for item in optimization_task.get("acceptance", []))
            and any("independent m1-008" in item.lower() for item in optimization_task.get("acceptance", [])),
            "W2-20 must require matched experiments, independent evaluation and no self-raised authority")
    require(set(telegram_task.get("dependencies", [])) >= {"W1-02", "W1-15", "W2-19", "W3-03"}
            and "schemas/telegram_mirror_receipt.schema.json" in telegram_task.get("paths", []),
            "W3-08 Telegram mirror must use canonical storage, consent, continuous thread and integration registry")
    require(any("secondary" in item.lower() and "canonical" in item.lower()
                for item in telegram_task.get("acceptance", []))
            and any("unlimited free storage" in item.lower() for item in telegram_task.get("acceptance", [])),
            "W3-08 must keep Telegram secondary and reject unlimited-free-storage claims")
    require(set(format_task.get("dependencies", [])) >= {"W1-02", "W1-15", "W5-02"}
            and "schemas/storage_format_manifest.schema.json" in format_task.get("paths", []),
            "W5-04 format registry must build on canonical ingestion/storage/consent")
    require(any("opaque_preserved" in item.lower() for item in format_task.get("acceptance", []))
            and any("signature/magic" in item.lower() for item in format_task.get("acceptance", [])),
            "W5-04 must preserve unknown formats and detect by content, not extension alone")
    require(set(residential_gate_task.get("dependencies", [])) >= {"W1-15", "W6-12", "W6-15"}
            and residential_gate_task.get("owner") == "M1-008",
            "W6-17 must independently gate residential egress marketplace activation")
    require(any("never trigger automatic route switching" in item.lower()
                for item in residential_gate_task.get("acceptance", [])),
            "W6-17 must prevent egress switching to bypass access denial")

    floor_policy = manifest.get("external_floor_policy", {})
    require(floor_policy.get("one_canonical_event_store_and_agent_floor") is True
            and floor_policy.get("one_canonical_library_and_mission_dag") is True
            and floor_policy.get("consumer_chat_scraping_allowed") is False
            and floor_policy.get("private_cookie_or_session_extraction_allowed") is False
            and floor_policy.get("external_content_is_untrusted") is True,
            "external floors must use canonical control-plane ownership and prohibit hidden consumer scraping")
    golden_policy = manifest.get("golden_data_policy", {})
    require(golden_policy.get("quality_and_use_eligibility_are_independent") is True
            and golden_policy.get("gold_label_grants_training_permission") is False
            and golden_policy.get("hidden_chain_of_thought_collection_allowed") is False
            and golden_policy.get("explicit_training_eligibility_required") is True,
            "golden-data quality must not grant training rights or collect hidden reasoning")
    partner_policy = manifest.get("partner_discovery_policy", {})
    require(partner_policy.get("status") == "NOT_ENABLED"
            and partner_policy.get("enabled_by_default") is False
            and partner_policy.get("match_only_owner_approved_collaboration_capsules") is True
            and partner_policy.get("raw_private_library_matching_or_export_allowed") is False
            and partner_policy.get("sender_approval_of_exact_pitch_required") is True
            and partner_policy.get("recipient_acceptance_required") is True
            and partner_policy.get("silence_is_acceptance") is False
            and partner_policy.get("decline_keeps_all_unshared_context_private") is True
            and partner_policy.get("fifty_percent_discount_is_guaranteed") is False
            and partner_policy.get("reciprocal_pitches_require_independent_sender_approval") is True
            and partner_policy.get("mutual_collaboration_requires_both_pitches_reviewed") is True,
            "partner discovery must remain opt-in, private by default and non-promissory")

    for task_id, expected_owner in (("W3-11", "M1-004"), ("W6-18", "M1-002"),
                                    ("W6-19", "M1-002"), ("W6-20", "M1-008")):
        task = task_by_id.get(task_id)
        require(task is not None and task.get("owner") == expected_owner,
                f"{task_id} must exist with the canonical floor/data/partner owner")
        require(bool(task.get("paths")) and bool(task.get("acceptance")),
                f"{task_id} must declare owned paths and measurable acceptance")
        for field in ("required_artifacts", "interfaces", "budget_profile", "risk_tier", "non_goals"):
            require(bool(task.get(field)), f"{task_id} must declare {field}")
    require(set(task_by_id["W3-11"].get("dependencies", [])) >= {"W1-01", "W1-02", "W1-11", "W2-17", "W3-01", "W3-03", "W3-04"},
            "W3-11 must connect floors to canonical auth, EventStore, relay, browser and integration security")
    require(set(task_by_id["W6-18"].get("dependencies", [])) >= {"W1-02", "W2-07", "W2-15", "W6-16"}
            and any("gold label" in item.lower() and "training" in item.lower()
                    for item in task_by_id["W6-18"].get("acceptance", [])),
            "W6-18 must keep golden-data quality independent from training eligibility")
    require(set(task_by_id["W6-19"].get("dependencies", [])) >= {"W1-15", "W2-17", "W3-03", "W3-08", "W6-16"}
            and any("decline" in item.lower() and "private" in item.lower()
                    for item in task_by_id["W6-19"].get("acceptance", []))
            and any("reciprocal pitch" in item.lower() and "independently approves" in item.lower()
                    for item in task_by_id["W6-19"].get("acceptance", [])),
            "W6-19 must require scoped consent, ChatGPT/app integration and private decline semantics")
    require(set(task_by_id["W6-20"].get("dependencies", [])) >= {"W3-04", "W6-16", "W6-18", "W6-19"}
            and task_by_id["W6-20"].get("owner") == "M1-008",
            "W6-20 must independently gate partner privacy, training provenance and security")

    require(DECISION_SCHEMA_PATH.is_file(), "DecisionReceipt JSON Schema is missing")
    try:
        decision_schema = json.loads(DECISION_SCHEMA_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValidationError(f"invalid DecisionReceipt schema JSON: {exc}") from exc
    require(
        decision_schema.get("$schema") == "https://json-schema.org/draft/2020-12/schema",
        "DecisionReceipt schema must use JSON Schema 2020-12",
    )
    require(decision_schema.get("type") == "object",
            "DecisionReceipt schema must describe an object")
    require(decision_schema.get("additionalProperties") is False,
            "DecisionReceipt must reject untyped/private extra fields")
    require(REQUIRED_DECISION_FIELDS.issubset(set(decision_schema.get("required", []))),
            "DecisionReceipt schema is missing required evidence fields")
    decision_properties = decision_schema.get("properties", {})
    require("rationale" in decision_properties and "evidence" in decision_properties,
            "DecisionReceipt must store concise rationale and structured evidence")
    require("chain_of_thought" not in decision_properties,
            "private model chain-of-thought must not be a DecisionReceipt field")
    for field in ("consequence_severity", "human_approval", "reversible"):
        require(field in decision_properties,
                f"DecisionReceipt must include consequence/approval field {field}")
    evidence_schema = decision_properties.get("evidence", {}).get("items", {})
    require("content_sha256" in evidence_schema.get("required", []),
            "every DecisionReceipt evidence item must pin a source content hash")
    confidence_schema = decision_properties.get("confidence", {})
    require("method" in confidence_schema.get("required", []),
            "DecisionReceipt confidence must include its calibration method")

    for schema_path, schema_label, required_fields in (
        (RESOURCE_RESERVATION_SCHEMA_PATH, "ResourceReservation", {
            "schema_version", "reservation_id", "request_id", "node_id", "resource_kind",
            "resource_bytes", "reserved_by_task_id", "worker_id", "state", "created_at",
            "expires_at", "idempotency_key", "node_fingerprint", "policy_version",
        }),
        (NEXT_ACTION_CANDIDATE_SCHEMA_PATH, "NextActionCandidate", {
            "schema_version", "candidate_id", "action_type", "title", "source_ids",
            "authorship", "lineage", "readiness", "priority_band", "score",
            "score_policy_version", "evidence_snapshot_sha256", "created_at", "updated_at",
        }),
        (COMPUTE_CHECKPOINT_SCHEMA_PATH, "ComputeCheckpointManifest", {
            "schema_version", "checkpoint_id", "mission_id", "task_id", "logical_run_id",
            "run_attempt_id", "session_id", "created_at", "checkpoint_reason",
            "task_spec_sha256", "event_cursor", "model_profile", "workspace",
            "agent_state", "artifact", "integrity",
        }),
        (COMPUTE_RESUME_SCHEMA_PATH, "ComputeResumeReceipt", {
            "schema_version", "resume_id", "checkpoint_id", "checkpoint_sha256",
            "mission_id", "task_id", "logical_run_id", "previous_attempt_id",
            "new_attempt_id", "new_session_id", "source_instance_id",
            "target_instance_id", "target_backend_profile_id", "task_spec_sha256",
            "resume_from_event_cursor", "fencing_token", "model_compatibility_verdict",
            "workspace_restore_verdict", "kv_cache_disposition",
            "completed_action_dedupe_count", "resumed_at", "verdict",
        }),
        (COMPUTE_FAILOVER_SCHEMA_PATH, "ComputeFailoverPolicy", {
            "schema_version", "policy_id", "mission_id", "enabled", "approved_by",
            "approval_receipt_id", "allowed_backend_profile_ids", "allowed_provider_skus",
            "max_replacement_attempts", "max_hourly_cost", "max_additional_total_cost",
            "max_total_runtime_minutes", "expires_at", "require_model_compatibility",
            "require_checkpoint_integrity", "tab_reload_can_trigger_failover", "created_at",
        }),
        (WEB_SOURCE_EVIDENCE_SCHEMA_PATH, "WebSourceEvidence", {
            "schema_version", "evidence_id", "mission_id", "task_id", "run_id", "url",
            "canonical_url", "publisher", "title", "retrieved_at", "content_sha256",
            "byte_length", "artifact_id", "extractor_version", "trust_label", "source_policy_ref",
        }),
        (AGENT_OBSERVABILITY_SCHEMA_PATH, "AgentObservabilitySnapshot", {
            "schema_version", "snapshot_id", "mission_id", "generated_at", "window_seconds",
            "event_cursor", "freshness", "agent_counts", "aggregate", "per_agent", "provenance",
        }),
        (ASSISTANT_CONTEXT_ITEM_SCHEMA_PATH, "AssistantContextItem", {
            "schema_version", "context_item_id", "identity_key_sha256", "content_sha256",
            "kind", "created_at", "origin", "sources", "destination", "payload", "state",
            "duplicate_resolution",
        }),
        (ASSISTANT_CONTEXT_CLAIM_SCHEMA_PATH, "AssistantContextClaimReceipt", {
            "schema_version", "receipt_id", "context_item_id", "context_item_sha256",
            "claim_generation", "actor_id", "actor_type", "assistant_session_id",
            "transition", "occurred_at", "idempotency_key",
        }),

        (CONVERSATION_SEGMENT_SCHEMA_PATH, "ConversationSegmentManifest", {
            "schema_version", "segment_id", "conversation_thread_id", "sequence", "created_at",
            "previous_segment_id", "source_message_refs", "source_archive_refs", "context_pack",
            "execution", "continuity", "visible_thread",
        }),
        (WEB_EGRESS_POLICY_SCHEMA_PATH, "WebEgressPolicy", {
            "schema_version", "policy_id", "mission_id", "default_route",
            "local_residential_ip_egress", "contributor_residential_egress",
            "max_concurrent_requests_per_host", "minimum_interval_ms_per_host",
            "max_requests_per_host_per_hour", "max_bytes_per_task", "respect_robots_policy",
            "respect_site_terms_and_api_quotas", "shared_cache", "conditional_requests",
            "on_http_429", "on_http_403_or_captcha", "proxy_rotation_to_bypass_blocks",
            "rpc_is_separate_pool", "created_at",
        }),

        (RESOURCE_FRICTION_EVENT_SCHEMA_PATH, "ResourceFrictionEvent", {
            "schema_version", "event_id", "mission_id", "occurred_at", "friction_type",
            "severity", "source_refs", "subject", "observed", "policy_context", "dedupe_key",
        }),
        (OPTIMIZATION_PROPOSAL_SCHEMA_PATH, "OptimizationProposal", {
            "schema_version", "proposal_id", "mission_id", "created_at", "trigger_event_ids",
            "problem_statement", "hypothesis", "target_subsystem", "baseline", "experiment",
            "expected_gain", "risk", "budget", "rollback", "ownership", "approval_state",
        }),
        (STORAGE_FORMAT_MANIFEST_SCHEMA_PATH, "StorageFormatManifest", {
            "schema_version", "artifact_id", "tenant_id", "source_sha256", "byte_length",
            "detected_mime", "format_family", "detection_method", "ingested_at", "storage_ref",
            "classification", "parser_state", "provenance", "consent", "retention", "derivatives",
        }),
        (TELEGRAM_MIRROR_RECEIPT_SCHEMA_PATH, "TelegramMirrorReceipt", {
            "schema_version", "receipt_id", "tenant_id", "conversation_thread_id", "context_item_ids",
            "canonical_artifact_refs", "telegram_chat_id_hash", "telegram_message_ids", "mirror_state",
            "encrypted_before_upload", "occurred_at", "canonical_remains_authoritative",
        }),
        (AGENT_OBSERVABILITY_SCHEMA_PATH, "AgentObservabilitySnapshot", {
            "schema_version", "snapshot_id", "mission_id", "generated_at", "window_seconds",
            "event_cursor", "freshness", "agent_counts", "aggregate", "per_agent", "provenance",
        }),
        (ASSISTANT_CONTEXT_ITEM_SCHEMA_PATH, "AssistantContextItem", {
            "schema_version", "context_item_id", "identity_key_sha256", "content_sha256",
            "kind", "created_at", "origin", "sources", "destination", "payload", "state",
            "duplicate_resolution",
        }),
        (ASSISTANT_CONTEXT_CLAIM_SCHEMA_PATH, "AssistantContextClaimReceipt", {
            "schema_version", "receipt_id", "context_item_id", "context_item_sha256",
            "claim_generation", "actor_id", "actor_type", "assistant_session_id",
            "transition", "occurred_at", "idempotency_key",
        }),
    ):
        require(schema_path.is_file(), f"{schema_label} JSON Schema is missing")
        try:
            schema = json.loads(schema_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise ValidationError(f"invalid {schema_label} schema JSON: {exc}") from exc
        require(schema.get("$schema") == "https://json-schema.org/draft/2020-12/schema",
                f"{schema_label} schema must use JSON Schema 2020-12")
        require(schema.get("type") == "object" and schema.get("additionalProperties") is False,
                f"{schema_label} schema must be a strict typed object")
        require(required_fields.issubset(set(schema.get("required", []))),
                f"{schema_label} schema is missing required fields")


    observability_schema = json.loads(AGENT_OBSERVABILITY_SCHEMA_PATH.read_text(encoding="utf-8"))
    aggregate_properties = observability_schema.get("properties", {}).get("aggregate", {}).get("properties", {})
    require("output_tokens_per_second" in aggregate_properties
            and aggregate_properties.get("output_rate_formula", {}).get("const") ==
            "SUM_UNIQUE_OUTPUT_TOKENS_IN_WINDOW_DIVIDED_BY_WALL_WINDOW_SECONDS",
            "aggregate telemetry schema must define an explicit unique-token rate formula")
    context_schema = json.loads(ASSISTANT_CONTEXT_ITEM_SCHEMA_PATH.read_text(encoding="utf-8"))
    require(context_schema.get("properties", {}).get("duplicate_resolution", {}).get("properties", {})
            .get("automatic_merge_allowed", {}).get("const") is False,
            "near-duplicate context items must never auto-merge")
    claim_schema = json.loads(ASSISTANT_CONTEXT_CLAIM_SCHEMA_PATH.read_text(encoding="utf-8"))
    require("PICKED_UP" in claim_schema.get("properties", {}).get("transition", {}).get("enum", [])
            and "APPLIED" in claim_schema.get("properties", {}).get("transition", {}).get("enum", []),
            "assistant context claim receipt must distinguish PICKED_UP from APPLIED")


    segment_schema = json.loads(CONVERSATION_SEGMENT_SCHEMA_PATH.read_text(encoding="utf-8"))
    visible_thread = segment_schema.get("properties", {}).get("visible_thread", {}).get("properties", {})
    require(visible_thread.get("same_thread_id", {}).get("const") is True
            and visible_thread.get("new_chat_action_required", {}).get("const") is False,
            "conversation segment schema must preserve one visible thread without a manual new-chat action")
    require(segment_schema.get("properties", {}).get("continuity", {}).get("properties", {})
            .get("original_messages_preserved", {}).get("const") is True,
            "conversation segment schema must preserve original messages")

    web_policy_schema = json.loads(WEB_EGRESS_POLICY_SCHEMA_PATH.read_text(encoding="utf-8"))
    web_properties = web_policy_schema.get("properties", {})
    require(web_properties.get("local_residential_ip_egress", {}).get("const") is False
            and web_properties.get("contributor_residential_egress", {}).get("const") is False
            and web_properties.get("proxy_rotation_to_bypass_blocks", {}).get("const") is False,
            "web egress policy schema must forbid residential default egress and proxy bypass")


    adaptive_egress = web_properties.get("adaptive_control", {})
    adaptive_props = adaptive_egress.get("properties", {})
    require(adaptive_props.get("mode", {}).get("const") == "ADAPTIVE_PER_HOST_AND_ROUTE"
            and adaptive_props.get("authorization_required_to_raise_ceiling", {}).get("const") is True
            and adaptive_props.get("decrease_on_429", {}).get("const") is True
            and adaptive_props.get("honor_retry_after", {}).get("const") is True,
            "web egress schema must implement adaptive per-host budgets within authorized ceilings")
    human_challenge = web_properties.get("human_challenge", {}).get("properties", {})
    require(human_challenge.get("captcha_action", {}).get("const") ==
            "PAUSE_AND_REQUEST_USER_IN_SAME_AUTHORIZED_SESSION"
            and human_challenge.get("automated_bypass_allowed", {}).get("const") is False
            and human_challenge.get("switch_egress_after_challenge_denial", {}).get("const") is False,
            "CAPTCHA must be a same-session human checkpoint, never an automated or IP-switch bypass")
    require(web_properties.get("residential_egress_use", {}).get("const") ==
            "DISABLED_EXCEPT_SEPARATE_APPROVED_CUSTOMER_AUTHORIZED_TEST_SESSION",
            "residential egress must be separate approved customer-authorized testing only")

    manifest_egress = manifest["durability_policy"].get("web_egress", {})
    adaptive_manifest = manifest_egress.get("adaptive_policy", {})
    require(adaptive_manifest.get("mode") == "ADAPTIVE_PER_HOST_AND_ROUTE"
            and adaptive_manifest.get("proxy_rotation_after_access_denial") is False
            and adaptive_manifest.get("other_hosts_continue_independently") is True
            and manifest_egress.get("max_concurrency_per_host_is_not_universal_one") is True,
            "manifest must reject a universal one-request cap and require adaptive, isolated host budgets")
    telegram_policy = manifest["durability_policy"].get("telegram_mirror_policy", {})
    require(telegram_policy.get("enabled_by_default") is False
            and telegram_policy.get("telegram_is_secondary_mirror") is True
            and telegram_policy.get("unlimited_free_storage_claim_allowed") is False
            and telegram_policy.get("restore_without_telegram_required") is True,
            "Telegram must remain an opt-in secondary mirror and never be claimed as unlimited canonical storage")
    format_policy = manifest["durability_policy"].get("storage_format_registry", {})
    require(format_policy.get("original_bytes_preserved") is True
            and format_policy.get("unknown_format_action") == "OPAQUE_PRESERVED_AND_CREATE_REVIEW_TASK"
            and format_policy.get("untrusted_parser_sandbox_required") is True
            and format_policy.get("secrets_ingest_into_memory_forbidden") is True,
            "format registry must preserve originals, quarantine unknown formats and keep secrets out of memory")

    reservation_schema = json.loads(RESOURCE_RESERVATION_SCHEMA_PATH.read_text(encoding="utf-8"))
    resource_kinds = reservation_schema.get("properties", {}).get("resource_kind", {}).get("enum", [])
    require(set(resource_kinds) >= {"HOST_RAM", "GPU_HBM"},
            "resource reservation must distinguish host RAM from GPU HBM")
    validate_start_here_links()
    return len(roles), len(waves), len(task_ids)


def validate_start_here_links() -> None:
    require(START_HERE.is_file(), "START_HERE mission entrypoint is missing")
    text = START_HERE.read_text(encoding="utf-8")
    links = re.findall(r"(?<!!)\[[^\]]+\]\(([^)]+)\)", text)
    for raw_target in links:
        target = unquote(raw_target.strip())
        if not target or target.startswith(("#", "https://", "http://", "mailto:", "tel:")):
            continue
        target = target.split("#", 1)[0].split("?", 1)[0]
        if not target:
            continue
        resolved = (START_HERE.parent / target).resolve()
        require(resolved.is_relative_to(ROOT.resolve()),
                f"START_HERE link escapes repository: {raw_target}")
        require(resolved.exists(),
                f"START_HERE contains a broken local link: {raw_target}")


def main() -> int:
    try:
        role_count, wave_count, task_count = validate_manifest()
    except (ValidationError, OSError, KeyError, TypeError) as exc:
        print(f"MISSION CONTRACT: FAIL: {exc}", file=sys.stderr)
        return 1

    print("MISSION CONTRACT: PASS")
    print(f"Mission: CC-MASTER-2026-12-04")
    print(f"Roles: {role_count} | Waves: {wave_count} | Tasks: {task_count}")
    print("Single-parent PR, branch/worktree isolation, single-writer integration,")
    print("independent evaluation and safe default permissions: verified.")
    print("Runtime deployment and live agent reservations are not inferred by this lint.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
