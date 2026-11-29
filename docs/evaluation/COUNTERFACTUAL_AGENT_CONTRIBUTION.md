# Counterfactual Agent Contribution and Workflow Gating

Status: research/evaluation plan. This is not a live reward or payment system.

## 1. Why team output needs attribution

A team may finish a task successfully without every agent or every review stage having contributed. More workers can also increase duplicate retrieval, conflicting patches, context cost and merge overhead.

The factory should estimate the marginal value of roles and workflow components. This helps answer:
- Does a second reviewer find regressions the first reviewer misses?
- Does a domain specialist materially improve accepted-task quality?
- Does another planner reduce rework or merely restate the plan?
- Can a stage be skipped for low-risk tasks without reducing quality?
- Which model/role combination delivers the most accepted work per GPU second?

This is for system optimization and diagnosis. Internal agents do not need a token-based reward currency.

## 2. Matched counterfactual experiments

For frozen tasks, compare the full workflow with controlled variants:
- solo owner;
- owner + reviewer;
- owner + test/reproduction agent;
- owner + domain specialist;
- selected roles removed one at a time;
- optional stage skipped under a deterministic policy.

Keep model/runtime, task, context, tools, budgets and evaluator fixed. Record the exact configuration and random seed. Estimate the marginal difference in accepted quality, regression rate, wall time, cost and rework.

A single successful or failed run is not enough to assign stable credit. Use repeated task families, report uncertainty and test whether a result generalizes to a new task set.

## 3. Separate three kinds of credit

- **Outcome credit:** did the task or patch pass independent evaluation?
- **Causal contribution:** what changed when a role, tool or workflow stage was removed or altered under a matched experiment?
- **Operational cost:** how much inference, tool time, GPU time and integration effort did it consume?

Do not infer causal contribution from token volume, number of messages, or self-reported confidence. A role that produces fewer tokens may still prevent an expensive regression.

## 4. Adaptive workflow skipping

A future optimizer may skip optional or redundant stages only when:
- deterministic task-risk classification allows it;
- required evidence is already present;
- protected tests and policy gates remain intact;
- the skip policy was evaluated on a sealed holdout;
- a fallback path can restore the full workflow when uncertainty or failure appears.

Never skip security review, financial invariant tests, protected evaluator checks, human approval where required, or actual-diff scope verification. An LLM's assertion that a review is unnecessary is not sufficient.

## 5. Research references

- Shapley-Coop (NeurIPS 2025) studies marginal-contribution credit allocation and structured collaboration among self-interested agents.
- LangMARL (EMNLP 2026) explores agent-level language credit assignment and policy improvement in cooperative multi-agent settings.
- COSAC (to appear at NeurIPS 2026, arXiv:2604.17693) studies counterfactual credit assignment for sequential cooperative teams.
- Learning What to Skip (arXiv:2609.30734) studies counterfactual decisions to omit workflow components under evaluated conditions.

These are research directions, not off-the-shelf production schedulers. RL/policy optimization is deferred. The MVP should start with simple paired ablations and deterministic, risk-bounded workflow rules.

## 6. Promotion criteria

Only use contribution estimates to change staffing or optional workflow composition after:
- repeated matched trials;
- independent outcome grading;
- no drop in hard-gate coverage;
- measured cost/time reduction or quality gain;
- a sealed-holdout result;
- a rollback path to the full baseline workflow.

When evidence is insufficient, keep the full safe workflow rather than guessing which role can be removed.