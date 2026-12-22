# External Agent Identity and A2A Security

Status: requirements for future federation. The initial local swarm remains a private, control-plane-managed worker fleet.

## 1. Trust boundary

Internal workers are provisioned by the factory's identity and capability service. External A2A agents are untrusted peers until authentication, capability and task admission succeed.

A protocol-compatible agent is not automatically trusted. An AgentCard is a claim about capabilities, not proof that the remote implementation actually enforces them.

## 2. Internal identity

Assign each worker a stable internal identity and short-lived workload credential. Bind each request to:
- worker identity;
- approved task/goal and ChangeIntent;
- capability and resource scope;
- credential issuer and expiry;
- policy version;
- revocation state.

Use authenticated transport and server-side authorization. Reputation is evidence for routing decisions only; it never grants permissions or bypasses deterministic gates.

## 3. External A2A identity

For an external agent boundary:
- require HTTPS/TLS and server identity verification;
- authenticate every request and authorize every capability server-side;
- validate the AgentCard URL, transport, tenant and declared security schemes;
- verify signed AgentCards when the remote service uses JWS signatures;
- bind delegated grants to exact capabilities, task scope, expiry and audience;
- support revocation and prevent replay of stale grants;
- restrict outbound endpoint fetching to prevent SSRF and internal-network access;
- treat all peer artifacts, tool results and card metadata as untrusted input.

Blockchain identity or a public reputation registry may help an open agent marketplace, but it is unnecessary overhead for a private single-operator fleet. ERC-8004 is an optional external ecosystem standard, not our internal authority service.

## 4. A2A threat cases

Test at least:
- AgentCard spoofing and look-alike names;
- capability cloaking: declared skills do not match actual behavior;
- agent-side request forgery through peer-supplied URLs or resource references;
- artifact-triggered script injection during preview, indexing or execution;
- cyclic delegation and unbounded peer-task fan-out;
- half-open task flooding and resource exhaustion;
- stale/replayed credentials, revoked grants and tenant confusion;
- malicious tool results or retrieved instructions attempting to override local policy.

The A2ASecBench taxonomy is a useful starting point for protocol-level tests. Its cases should be adapted to our concrete local protocol and tool adapters.

## 5. Capability binding

An external capability is not a free-form string. Bind it to:
- operation and resource schema;
- allowed targets and data classes;
- tool endpoint and version;
- rate/concurrency limits;
- task and goal identity;
- expiry and revocation;
- audit and output-handling policy.

Unknown or ambiguous capabilities are denied. A remote agent cannot claim it has a safe sandbox; require evidence and treat it as untrusted if not independently established.

## 6. Audit and privacy

Record peer identity, AgentCard digest, grant ID, task ID, intent version, tool scopes and artifact hashes. Do not log credentials, private prompts, wallet details or full sensitive payloads by default.

## 7. Identity and reputation standards

- A2A specification defines established transport/authentication mechanisms and supports optional signed AgentCards; it is the first interoperability reference.
- ERC-8004 provides on-chain identity/reputation/validation registries and may be relevant if the factory later discovers and hires permissionless external agents.
- For internal routing, maintain an off-chain evidence-based reliability record from independently evaluated work. Do not use reputation as a security control or an excuse to widen an agent's authority.