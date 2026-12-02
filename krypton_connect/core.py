"""Pilot catalogue, unit economics and source-linked extractive memory summary."""
from __future__ import annotations

import hashlib
import re
from collections import Counter
from dataclasses import asdict, dataclass
from decimal import Decimal, ROUND_HALF_UP
from typing import Any

CENT = Decimal("0.01")
MAX_SUMMARY_CHARS = 100_000

@dataclass(frozen=True)
class Plan:
    plan_id: str
    name: str
    gross_monthly_eur: Decimal
    data_gb: Decimal
    ai_cost_eur: Decimal
    ai_allowance_label: str
    description: str
    sellable: bool = False
    status: str = "DESIGN_ONLY_NO_OPERATOR_CONTRACT"

PLANS = (
    Plan("connect", "Connect", Decimal("4.99"), Decimal("1"), Decimal("0.35"),
         "0.10M tokens, planning allowance", "1 GB data concept and a small AI allowance."),
    Plan("creator", "Creator", Decimal("9.99"), Decimal("5"), Decimal("0.90"),
         "0.50M tokens, planning allowance", "5 GB data concept and creator AI allowance."),
    Plan("power", "Power", Decimal("19.99"), Decimal("15"), Decimal("1.80"),
         "1.00M tokens, planning allowance", "15 GB data concept and larger AI allowance."),
)

@dataclass(frozen=True)
class CostAssumptions:
    vat_rate: Decimal = Decimal("0.21")  # Latvia scenario only; confirm actual bundle treatment.
    wholesale_data_eur_per_gb: Decimal = Decimal("0.40")  # Placeholder, not a carrier quote.
    esim_ops_eur: Decimal = Decimal("0.20")
    psp_percent: Decimal = Decimal("0.015")  # Placeholder; replace with signed PSP terms.
    psp_fixed_eur: Decimal = Decimal("0.25")
    support_eur: Decimal = Decimal("0.30")
    platform_eur: Decimal = Decimal("0.10")
    organic_cac_eur: Decimal = Decimal("0.20")  # Founder time/content allowance, not zero.
    refund_fraud_eur: Decimal = Decimal("0.05")
    regulatory_allocation_eur: Decimal = Decimal("0.0333")  # 200 EUR/year / 500 users / 12.

@dataclass(frozen=True)
class UnitEconomics:
    plan_id: str
    gross_revenue_eur: Decimal
    vat_assumption_eur: Decimal
    net_revenue_eur: Decimal
    data_cost_eur: Decimal
    ai_cost_eur: Decimal
    esim_ops_eur: Decimal
    psp_fee_eur: Decimal
    support_eur: Decimal
    platform_eur: Decimal
    organic_cac_eur: Decimal
    refund_fraud_eur: Decimal
    regulatory_allocation_eur: Decimal
    variable_cost_eur: Decimal
    contribution_eur: Decimal
    contribution_margin_percent: Decimal
    sellable: bool

def _money(value: Decimal) -> Decimal:
    return value.quantize(CENT, rounding=ROUND_HALF_UP)

def get_plan(plan_id: str) -> Plan:
    for plan in PLANS:
        if plan.plan_id == plan_id:
            return plan
    raise KeyError("Unknown plan: " + plan_id)

def public_plans() -> list[dict[str, Any]]:
    result = []
    for plan in PLANS:
        item = asdict(plan)
        result.append({k: str(v) if isinstance(v, Decimal) else v for k, v in item.items()})
    return result

def calculate_unit_economics(plan_id: str, wholesale_data_eur_per_gb: Decimal | None = None) -> UnitEconomics:
    plan = get_plan(plan_id)
    defaults = CostAssumptions()
    if wholesale_data_eur_per_gb is not None:
        defaults = CostAssumptions(wholesale_data_eur_per_gb=wholesale_data_eur_per_gb)
    if any(v < 0 for v in asdict(defaults).values()):
        raise ValueError("Cost assumptions must be non-negative.")
    if defaults.vat_rate >= 1 or defaults.psp_percent >= 1:
        raise ValueError("VAT and PSP percentages must be fractions below one.")

    gross = plan.gross_monthly_eur
    net = gross / (Decimal("1") + defaults.vat_rate)
    vat = gross - net
    data_cost = plan.data_gb * defaults.wholesale_data_eur_per_gb
    psp_fee = gross * defaults.psp_percent + defaults.psp_fixed_eur
    parts = (
        data_cost, plan.ai_cost_eur, defaults.esim_ops_eur, psp_fee,
        defaults.support_eur, defaults.platform_eur, defaults.organic_cac_eur,
        defaults.refund_fraud_eur, defaults.regulatory_allocation_eur,
    )
    variable = sum(parts, Decimal("0"))
    contribution = net - variable
    margin = contribution / net * Decimal("100") if net else Decimal("0")
    return UnitEconomics(
        plan_id=plan_id,
        gross_revenue_eur=_money(gross),
        vat_assumption_eur=_money(vat),
        net_revenue_eur=_money(net),
        data_cost_eur=_money(data_cost),
        ai_cost_eur=_money(plan.ai_cost_eur),
        esim_ops_eur=_money(defaults.esim_ops_eur),
        psp_fee_eur=_money(psp_fee),
        support_eur=_money(defaults.support_eur),
        platform_eur=_money(defaults.platform_eur),
        organic_cac_eur=_money(defaults.organic_cac_eur),
        refund_fraud_eur=_money(defaults.refund_fraud_eur),
        regulatory_allocation_eur=_money(defaults.regulatory_allocation_eur),
        variable_cost_eur=_money(variable),
        contribution_eur=_money(contribution),
        contribution_margin_percent=margin.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP),
        sellable=plan.sellable,
    )

def economics_json(item: UnitEconomics) -> dict[str, str | bool]:
    return {k: str(v) if isinstance(v, Decimal) else v for k, v in asdict(item).items()}

_SECRET_PATTERNS = (
    (re.compile(r"(?i)\b(?:api[_ -]?key|secret|password|access[_ -]?token|refresh[_ -]?token)\b\s*[:=]\s*[^\s,;]+"), "[REDACTED_SECRET]"),
    (re.compile(r"(?i)\bBearer\s+[A-Za-z0-9._~+/=-]+"), "Bearer [REDACTED]"),
    (re.compile(r"\bsk-[A-Za-z0-9_-]{16,}\b"), "[REDACTED_API_KEY]"),
    (re.compile(r"(?i)\b0x[a-f0-9]{64}\b"), "[REDACTED_PRIVATE_KEY]"),
)
_SENSITIVE_LINE = re.compile(r"(?i).*(seed phrase|recovery phrase|mnemonic phrase|private key).*")
_DECISION = re.compile(r"(?i)\b(decision|decided|must|do not|never|agreed|will use|решение|решил|решили|нужно|должен|не использовать|запретить|оставить)\b")
_TASK = re.compile(r"(?i)\b(todo|next step|implement|build|create|test|fix|investigate|follow[- ]?up|задача|сделать|создать|реализовать|проверить|исправить|следующий шаг)\b")
_RISK = re.compile(r"(?i)\b(blocked|blocker|risk|unsafe|security|privacy|legal|unverified|unknown|блокер|риск|опасно|безопасност|конфиденциальност|юридическ|не подтвержден|неизвестно)\b")
_PRIORITY = re.compile(r"(?i)\b(live|sign|send|wallet|private key|payment|borrow|deploy|merge|gdpr|mica|sprk|санкци|ключ|подпис|отправк|платеж|заем|кредит)\b")
_STOPWORDS = {"the","and","for","with","that","this","from","have","will","into","your","что","это","для","как","или","при","надо","нужно","быть","есть","будет","about","not","are","was","were","but","our","you","they","their"}

def redact_sensitive(text: str) -> tuple[str, int]:
    count = 0
    output = []
    for line in text.splitlines():
        if _SENSITIVE_LINE.match(line):
            output.append("[REDACTED_SENSITIVE_LINE]")
            count += 1
            continue
        safe = line
        for pattern, replacement in _SECRET_PATTERNS:
            safe, n = pattern.subn(replacement, safe)
            count += n
        output.append(safe)
    return "\n".join(output), count

def summarize_selected_text(text: str, source_label: str = "selected-text") -> dict[str, Any]:
    """Extract evidence-linked lines from user-selected text; no model call or persistence."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Provide selected text first.")
    if len(text) > MAX_SUMMARY_CHARS:
        raise ValueError("Selected text exceeds the 100,000 character pilot limit.")
    safe, redactions = redact_sensitive(text)
    source_hash = hashlib.sha256(text.encode("utf-8")).hexdigest()
    source_id = "src-" + source_hash[:12]
    chunks = []
    for number, line in enumerate(safe.splitlines(), start=1):
        content = line.strip()[:1200]
        if content:
            chunks.append({
                "text": content,
                "source_ref": source_id + ":L" + str(number),
                "chunk_id": hashlib.sha256((source_hash + ":" + str(number) + ":" + content).encode()).hexdigest()[:16],
                "line": number,
            })

    def pick(pattern: re.Pattern[str]) -> list[dict[str, Any]]:
        matches = [c for c in chunks if pattern.search(c["text"])]
        matches.sort(key=lambda c: (not bool(_PRIORITY.search(c["text"])), c["line"]))
        return matches[:8]

    decisions, tasks, risks = pick(_DECISION), pick(_TASK), pick(_RISK)
    questions = [c for c in chunks if "?" in c["text"]][:8]
    selected = {c["source_ref"] for c in decisions + tasks + risks + questions}
    supporting = [c for c in chunks if c["source_ref"] not in selected][:8]
    words = re.findall(r"[A-Za-zА-Яа-яЁё0-9_]{3,}", safe.lower())
    common_terms = [
        {"term": term, "count": n}
        for term, n in Counter(w for w in words if w not in _STOPWORDS and not w.isdigit()).most_common(10)
    ]

    def compact(items: list[dict[str, Any]]) -> list[dict[str, str]]:
        return [{
            "text": c["text"],
            "source_ref": c["source_ref"],
            "chunk_id": c["chunk_id"],
            "priority": "P0_REVIEW" if _PRIORITY.search(c["text"]) else "P1",
        } for c in items]

    return {
        "summary_type": "EXTRACTIVE_NOT_LLM",
        "source": {
            "source_id": source_id,
            "source_label": re.sub(r"[^A-Za-zА-Яа-яЁё0-9 _.-]", "", source_label)[:80] or "selected-text",
            "sha256": source_hash,
            "source_lines": len(text.splitlines()),
            "redactions": redactions,
        },
        "executive_summary": [c["text"] for c in (decisions[:3] + risks[:2] + tasks[:3])],
        "decisions": compact(decisions),
        "next_actions": compact(tasks),
        "risks_and_blockers": compact(risks),
        "open_questions": compact(questions),
        "supporting_context": compact(supporting),
        "common_terms": common_terms,
        "citation_map": [{"source_ref": c["source_ref"], "chunk_id": c["chunk_id"], "line": c["line"]} for c in chunks],
        "limitations": [
            "Deterministic extractive summary, not an LLM interpretation.",
            "Only selected text supplied to this request was processed; no disk, browser or chat-history scan.",
            "Contradictions, freshness, completeness and current repository state are not verified here.",
            "No permanent memory database is written. Canonical import/retrieval remains Miniature issue #25.",
            "This does not expose or store hidden chain-of-thought; it extracts user-facing decisions, tasks, risks and citations.",
        ],
    }
