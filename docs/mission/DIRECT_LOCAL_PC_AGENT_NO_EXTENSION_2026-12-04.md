# Direct Local PC Agent Without a Browser Extension

**Mission:** CC-MASTER-2026-12-04  
**Owner:** Miniature local-device runtime and capability broker  
**Status:** Implementation contract only — NOT IMPLEMENTED or device-qualified  
**First target:** Windows desktop; the hosted Command Center remains usable without this connector

## 1. Decision

Implement a small, standalone **Miniature Local PC Agent** in this repository. It must not depend on Scaling Chrome Extensions, a Chrome extension, a native-messaging extension host, a second Library, or another scheduler.

- **Browser:** Playwright over Chrome DevTools Protocol (CDP) for an explicitly authorised Chromium target. No extension required.
- **Windows desktop:** Microsoft UI Automation (UIA) to inspect and invoke accessible controls in a user-selected window. Mouse/keyboard injection is a separate, explicitly granted fallback.
- **Transport:** the local process initiates an authenticated outbound TLS session to the Miniature Mission API. Do not expose a localhost control server to a hosted origin.
- **Truth:** existing Mission API, TaskSpec, EventStore, EventEnvelope and fencing rules remain authoritative. The local process is an execution adapter, not a task registry or scheduler.

Scaling Chrome Extensions remains useful for existing extension-specific capture, adapters and its Library. It is optional and is not the owner or prerequisite of direct PC control.

## 2. Component boundary

`Hosted Command Center → authenticated Mission API → validated TaskSpec / device-scoped command → outbound paired device session → Miniature Local PC Agent → CDP browser adapter OR Windows UIA adapter → bounded result/evidence event → canonical EventStore / Agent Floor`

The agent must not create another task ledger, memory store, Library, function graph, scheduler or lease authority.

## 3. Browser adapter — no extension

Preferred connection order:

1. On supported Chrome versions, use Chrome's built-in Remote Debugging consent flow. The user explicitly enables remote debugging in Chrome and approves the connection prompt; show the selected browser session in the local UI.
2. Otherwise, launch a separately controlled Chrome/Chromium profile with a non-default `--user-data-dir` and loopback-only debugging endpoint. The user signs into that dedicated profile themselves if needed.
3. Attach Playwright through Chromium CDP and operate only on the browser target/profile explicitly granted to the active command.

Security:
- Chrome 136+ does not honour remote-debugging switches against the default Chrome data directory. Never work around this by copying cookies, editing the default profile or silently migrating the user's authenticated session.
- Never expose CDP to a network interface, public tunnel or hosted origin. Keep it loopback-only and bind the local client to the expected process/session.
- CDP is high-risk browser-control authority: short-lived grants, one selected profile, visible connection state and immediate revoke/STOP.
- Do not claim compatibility with every Chromium derivative/profile until a real device receipt proves it.
- Browser access is independent from Windows UIA access; deny one without disabling the other.

References:
- https://developer.chrome.com/blog/remote-debugging-port
- https://developer.chrome.com/docs/devtools/agents/get-started/configuration
- https://playwright.dev/docs/api/class-browsertype#browser-type-connect-over-cdp

## 4. Windows desktop adapter

Use Microsoft UI Automation as the primary desktop interface. A Python implementation may use a maintained UIA client such as pywinauto's `uia` backend after a compatibility probe. Keep the driver behind a Miniature-owned adapter so it can be replaced without changing TaskSpec or EventEnvelope.

MVP actions: enumerate visible top-level windows; identify the selected process/window; inspect its accessible UIA tree; read permitted control metadata/values; invoke a named accessible button/menu/control; set a value in an explicitly selected text field; report unsupported controls honestly.

Mouse/keyboard/coordinate injection is a different capability. It requires an explicit grant, an unlocked interactive desktop, a selected foreground window, a bounded action and a visible active-session indicator. Prefer UIA control patterns over coordinate clicks.

Rules:
- Run as the signed-in user; no administrator privilege by default; never cross UAC/secure-desktop boundaries.
- One foreground writer per device/window; serialize conflicting actions.
- Provide explicit pause/yield when the user takes control; do not capture all keyboard/mouse input to infer user activity.
- Password fields, payment/financial confirmation controls, security prompts and account-recovery flows are denied by default.
- No arbitrary shell, arbitrary process launch, unrestricted file access or privilege escalation from a desktop-click grant.
- Screen, microphone, camera and ambient capture are OFF by default and require separate visible, revocable grants.

References:
- https://learn.microsoft.com/en-us/windows/win32/winauto/uiauto-uiautomationoverview
- https://pywinauto.readthedocs.io/en/latest/getting_started.html

## 5. Device pairing and command contract

Pairing is initiated by the local user and binds device ID, tenant/account subject, device public-key fingerprint, OS/runtime version, explicit device label and a one-time short-lived nonce with replay protection.

Use revocable short-lived session credentials. Grants must specify target process/window/profile, permitted operations, expiry and mission/task scope. No reusable long-lived bearer token in browser storage.

Each command carries command/action ID, mission/task/run/session/device IDs, TaskSpec hash, lease/fencing generation when applicable, exact target, capability name, expiry and idempotency key. Reject stale generations, duplicate destructive actions, unknown targets, expired grants and commands outside the TaskSpec allowlist.

The local process connects outbound over TLS. The hosted service cannot make arbitrary requests to localhost. Local IPC between the supervisor and automation adapters uses OS ACLs and per-session identity; no unauthenticated named pipe or local HTTP listener.

### 5.1 In-tab access request and approval notification

The user-facing control is an approval request inside the authenticated Command Center tab. A browser/OS notification is a secondary attention mechanism, not the authorization mechanism.

Request flow:

1. The local PC Agent creates a schema-valid `LocalPcAccessRequest` and sends it over its paired outbound TLS session.
2. The Mission API validates the device session, actor, TaskSpec hash, exact target, capability, request expiry, idempotency key and current policy. It appends a `device.access.requested` event.
3. The hosted tab receives the pending request through the authenticated observer/event channel and displays a visible approval card. If the user granted browser notification permission, show a secondary browser notification linking back to the authenticated tab.
4. The card displays the exact app/window/profile, action, command executable + argv, working directory, target, files, network policy, timeout, output cap and whether the action changes data. Never show an ambiguous "agent wants PC access" prompt with hidden command details.
5. The user chooses DENY, ALLOW_ONCE or ALLOW_FOR_TASK. ALLOW_FOR_TASK is short-lived, action-limited and still pinned to the exact request hash, TaskSpec hash, device and target. No indefinite broad grant is offered by default.
6. The API appends an immutable `LocalPcCapabilityGrant` or denial receipt. The local agent verifies the signed/authorized grant and exact request hash before executing.
7. A changed executable, argv, working directory, target, capability, network scope, TaskSpec hash or lease generation requires a new request and approval.
8. The user can revoke from the tab or local agent at any time. Revocation/expiry preempts the action queue, cancels the current process and confirms process-tree termination before the state becomes STOPPED.

Request lifecycle:

`REQUESTED → PENDING_USER_APPROVAL → APPROVED | DENIED | EXPIRED → EXECUTING → COMPLETED | FAILED | STOPPED | REVOKED`

A browser notification click only opens the approval surface. It never directly authorizes or executes a PC command. If notification permission is denied, the in-tab pending-approval queue remains fully functional.

### 5.2 CLI and programmatic code execution

Expose a named `workspace.exec` capability rather than a generic "control everything" permission.

- The request uses an executable identifier/path plus an argument array. The implementation uses process creation with `shell=False`; it never concatenates model text into a shell command string.
- The selected working directory must resolve under the approved project/workspace root. Reject traversal, symlinks escaping the root and unapproved target paths.
- The grant pins the executable, argv, cwd, TaskSpec hash, device/session, network policy, timeout and output byte limit. A different command is a different approval request.
- Run as the signed-in user, never as Administrator. Do not bypass UAC, secure desktop, application sandboxes or OS permission prompts.
- Environment variables are an explicit allowlist; redact secret-looking output and never return credentials to the model.
- Network is denied unless the exact TaskSpec declares approved destinations and the user-approved request shows them.
- No arbitrary process launch, unrestricted file traversal, credential extraction, hidden persistence or background input capture. A code task runs in its approved worktree or named application target.
- Separate approval is required for browser navigation, reading page/DOM content, clicking controls, UI Automation, keyboard/pointer input, file writes and media capture.

Schemas:
- `schemas/local_pc_access_request.schema.json`
- `schemas/local_pc_capability_grant.schema.json`

The tab, API and device agent must validate these contracts independently. A notification is not a permission token; only a verified grant from the authenticated Mission API authorizes the exact action.

## 6. STOP, observation and audit

- Visible local state: connected / active / paused / stopped / revoked, plus emergency STOP.
- STOP revokes the active capability, rejects future commands, cancels the current action and terminates its child process tree. A stop acknowledgement is emitted only after termination is confirmed.
- The host supervisor independently observes the local agent process; worker self-report alone does not establish liveness.
- Append bounded, redacted events such as `device.paired`, `device.session.started`, `device.capability.granted`, `device.action.started`, `device.action.completed`, `device.action.denied` and `device.session.stopped` to the canonical EventStore using existing EventEnvelope identity/idempotency rules.
- Evidence identifies the selected app/window/profile, operation, result and relevant artifact hashes. Never persist passwords, cookies, full page contents, arbitrary screenshots or hidden prompts as event payloads.

## 7. First qualification sequence

1. Pair one Windows device with one-time user approval and revoke it.
2. Inspect a harmless test page through CDP without a Chrome extension.
3. Open an isolated browser profile as fallback and prove it cannot see default-profile cookies/tabs.
4. Inspect a harmless Windows test app through UIA and invoke a named test button/text field.
5. Reject an ungranted operation, unknown window, expired command and stale fencing token.
6. Serialize conflicting foreground actions and prove the user can pause/yield.
7. Prove STOP terminates the local action process tree, revokes the grant and records confirmed termination.
8. Restart the agent and recover device/session history from the canonical event ledger without creating another store.

A Windows device receipt records exact OS build, Chrome version, agent commit, adapter versions, granted capabilities, tests, unsupported surfaces and timestamp. Unit fakes do not qualify the actual PC. Cloud functionality remains usable if the device is absent or blocked.

## 8. Explicit non-goals

- No Scaling Chrome Extensions dependency or browser-extension requirement.
- No silent access to a default browser profile or copied session cookies.
- No hidden screen/audio/video/keystroke recording.
- No arbitrary desktop shell, admin rights, UAC bypass or unrestricted file/process access.
- No financial signing, payment confirmation, wallet signing, transaction sending or other high-consequence action.
- No new scheduler, EventStore, memory database, Library or task registry.
- This contract does not itself install or control the user's PC; a real Windows runtime and device qualification are still required.


## 5.3 Advanced user-authorized general commands

The standard allowlisted argv profile remains the default. Add an explicitly selected USER_AUTHORIZED_GENERAL_COMMAND profile for a user who chooses broader local control. It is not enabled at installation and is not inferred from a browser/desktop grant.

Every request appears in the authenticated Command Center tab and shows the exact executable/interpreter, argv and command/script bytes, target, working directory, files/paths, network destinations, timeout, output cap, data mutation and concrete risks. Bind approval to exact request and TaskSpec hashes, device, target, scope, expiry and action count.

Support DENY, ALLOW_ONCE, ALLOW_FOR_TASK and a bounded WORKSPACE_SESSION grant. A session grant is confined to named workspace roots, target device, time window, resource/network ceilings and maximum actions. Keep an always-visible session indicator, log every action/result and provide immediate revoke/STOP. High-impact/irreversible actions may still need a separate per-action acknowledgement.

Run as the signed-in user by default. Use process execution with shell=False; if the user explicitly chooses PowerShell/Bash or another interpreter, show that interpreter and the exact command bytes in argv. Administrator/system elevation requires separate OS-level confirmation for that individual action.

Do not reject an unfamiliar/complex command merely because it is unusual. Show accurate risk context and request the exact permission. General command permission is opt-in, scoped, visible and revocable; it is not hidden shell access. App-level permission cannot bypass Windows UAC, OS protections, provider terms or third-party access controls.
