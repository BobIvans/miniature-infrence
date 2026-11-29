"""miniature-infrence: MI300X coding inference factory control plane.

Local-first, CPU/mock-testable infrastructure implementing the Task 001
universal agent shell and the Task 002 inference-factory interfaces.

Hard rules encoded throughout this package:
- One durable task/decision ledger, one integration authority, one independent
  evaluator, one inference admission scheduler (separate from agent scheduling).
- Fail closed on unknown scope, stale state, or missing capability.
- Never count cached prompt, prefill, or rejected speculative tokens as
  committed generated output.
- All synthetic results are SIMULATED and never MI300X evidence.
"""

__version__ = "0.1.0"

CONTRACTS_SCHEMA_VERSION = "1.0.0"
