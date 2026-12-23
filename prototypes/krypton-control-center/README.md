# Krypton Control Center prototype

Static, no-build browser prototypes for product review.

## Open locally

Serve the repository root over localhost (required for media capture permissions), then open:

- \`/prototypes/krypton-control-center/index.html\`
- \`/prototypes/krypton-control-center/provider-workstation.html\`

The main dashboard is a local-only demo. The provider workstation uses browser media permissions only after a user click and stores selected recordings in the current browser profile's IndexedDB. Export the WebM and its JSON SHA-256 manifest. Browser storage is not encrypted corporate storage; use only consented media.

## Static test

With Node.js 20 or newer:

\`\`\`bash
node --test tests/krypton-control-center.test.mjs
\`\`\`

The tests parse the inline JavaScript and assert the explicit demo, safety, capture and paper-only Web3 boundaries. They do not replace browser/device end-to-end testing.

## Not connected

There are no provider credentials, external APIs, actual GPU telemetry, ASR workers, Codex CLI execution, Windows companion, wallet connections, financial transfers or live Web3 transactions. PR #127 remains frozen; don't treat mock GPU slots as actual capacity.
