"""infctl compute subcommands."""

from __future__ import annotations

import json


def _cmd_compute_nodes(args) -> int:
    from inference_factory.compute.registry import NodeRegistry
    from inference_factory.ledger.store import EventStore

    store = EventStore(args.db)
    try:
        reg = NodeRegistry(store)
        nodes = reg.list_nodes(include_offline=True)
        payload = [n.model_dump(mode="json") for n in nodes]
        print(json.dumps(payload, indent=2, sort_keys=True))
    finally:
        store.close()
    return 0


def _cmd_compute_probe(args) -> int:
    kind = args.kind
    if kind == "amd":
        from inference_factory.compute.agents.amd_smi_probe import (
            probe_amd_host,
        )

        print(json.dumps(probe_amd_host(), indent=2, sort_keys=True))
    elif kind == "nvidia":
        from inference_factory.compute.agents.nvidia_probe import (
            probe_nvidia_host,
        )

        print(json.dumps(probe_nvidia_host(), indent=2, sort_keys=True))
    else:
        msg = {"status": "windows probe not executed (use mock)"}
        print(json.dumps(msg, indent=2))
    return 0


def _cmd_compute_revoke(args) -> int:
    msg = {"revoked": args.node_id, "reason": args.reason}
    print(json.dumps(msg, sort_keys=True))
    return 0


def _cmd_compute_schemas(args) -> int:
    from inference_factory.contracts.schemas import export_schemas

    paths = export_schemas(args.target_dir)
    for p in paths:
        print(p)
    return 0


def register_compute_subparser(sub) -> None:
    c = sub.add_parser("compute", help="universal compute fabric operations")
    c_sub = c.add_subparsers(dest="compute_cmd", required=True)

    cn = c_sub.add_parser("nodes", help="list compute nodes")
    cn.add_argument("--db", default=":memory:")
    cn.set_defaults(fn=_cmd_compute_nodes)

    cp = c_sub.add_parser("probe", help="probe hardware")
    cp.add_argument("--kind", choices=["amd", "nvidia", "windows"], default="amd")
    cp.set_defaults(fn=_cmd_compute_probe)

    cr = c_sub.add_parser("revoke", help="revoke a node")
    cr.add_argument("node_id")
    cr.add_argument("--reason", default="manual")
    cr.set_defaults(fn=_cmd_compute_revoke)

    cs = c_sub.add_parser("schemas", help="export schemas")
    cs.add_argument("target_dir")
    cs.set_defaults(fn=_cmd_compute_schemas)
