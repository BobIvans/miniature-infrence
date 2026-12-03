"""CLI entry: ``python -m inference_factory.inference.loop_audit <config.json>``.

Prints the report JSON. Exit codes:
- 0 — report produced with no FAILED structural check (UNAVAILABLE/UNVERIFIED
  findings are not failures).
- 2 — at least one structural check FAILED.
- 1 — the injectable config could not be loaded/parsed.

This module deliberately lives beside the audit (not in ``cli/main.py``):
the loop audit is a standalone offline entry point and cli/main.py is owned
by another workstream this round.
"""

from __future__ import annotations

import argparse
import sys

from inference_factory.inference.loop_audit.audit import (
    LoopArchitectureAudit,
    LoopAuditConfigError,
)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="inference_factory.inference.loop_audit",
        description=(
            "Loop architecture audit (ADDENDUM V2 §5). Audits an INJECTABLE "
            "checkpoint config (inline dict or local JSON path) — never "
            "fetched from HF or any network endpoint."
        ),
    )
    parser.add_argument(
        "config",
        nargs="?",
        default=None,
        help="path to a checkpoint config JSON; omit for an all-UNAVAILABLE report",
    )
    parser.add_argument(
        "--runtime-source",
        default=None,
        help="optional local runtime/model source path; can only raise "
             "checkpoint-dependent parity hooks to UNVERIFIED, never VERIFIED",
    )
    args = parser.parse_args(argv)

    audit = LoopArchitectureAudit()
    try:
        report = audit.run(
            args.config,
            runtime_source=args.runtime_source,
            config_source=args.config,
        )
    except LoopAuditConfigError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    print(report.to_json())
    return 2 if report.failed_ids(section="structural") else 0


if __name__ == "__main__":
    sys.exit(main())
