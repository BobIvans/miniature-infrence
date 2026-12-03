# Krypton Wearable Voice + Vision Agent Integration

## Purpose
Extend the consent-first wearable hardware plan (parent PR #20) into a practical glasses/watch-to-voice-inference and coding-agent workflow for a Europe-based prototype.

## Product thesis
A wearable capture interface should make the existing Krypton assistant easier to invoke, not become a covert recorder or a separate AI platform. The phone/PC remains the companion gateway; Miniature remains the canonical task and inference control plane.

## Device roles
- Smart glasses: optional first-person camera and microphone input, with a visible/physical capture indicator and explicit capture control. Verify each device SDK, camera availability, permissions and regional availability before listing it as supported.
- Watch: push-to-talk, short voice notes, haptic notifications, task approvals and status controls. Treat camera support as device-specific and unverified until a model/SDK is selected; do not assume all watches have cameras.
- Phone/PC: pairing, consent screens, encrypted local queue, media review, source selection and network relay.
- AMD MI200/MI300X: optional remote inference workers only after provider access, ROCm compatibility, health and budget are evidenced. Local fallback handles capture, buffering and lightweight preprocessing.

## Interaction model
1. User presses a physical control or explicitly starts a capture session.
2. Companion displays active source and a persistent capture indicator; user can pause/stop immediately.
3. Voice is transcribed locally where practical; selected images/video are processed only within the granted task scope.
4. The agent proposes a transcript summary, answer or task plan with source/timestamp references.
5. Coding requests retrieve exact-SHA context through Studious RepoIntel and create isolated worker tasks.
6. The user reviews diffs and tests; agent opens Draft PRs. No automatic merge.

## Privacy and safety
- Camera/microphone capture OFF by default; no background recording until the user explicitly enables a defined mode.
- No covert bystander recording, face identification, emotion inference, biometric profiling or hidden location tracking.
- No RAM dumps, credential capture or unrestricted upload of raw wearable streams.
- Minimise capture; redact secrets; encrypt in transit/at rest; set retention and deletion; preserve revocation and audit receipts.
- External actions (posting, purchases, messages, payments, deployments, signing or merge) require separate action-specific approval.

## Prototype stages
- P0: phone + existing PC microphone/webcam; prove voice-to-task and user-visible controls.
- P1: watch as push-to-talk/status remote; test battery, latency, pairing and accessibility.
- P2: one selected glasses device with vendor-supported camera/microphone APIs; compare local preprocessing and remote inference.
- P3: only after evidence, add multi-device synchronization and optional edge AI acceleration.

## Evaluation
Measure speech recognition quality for RU/EN/LV, end-to-end latency, battery drain, thermal limits, upload bytes, retention footprint, consent comprehension, false activations and task success. Report device model, firmware, SDK, test conditions and confidence intervals. No claims of superior performance or universal compatibility before testing.

## Scope and status
- Documentation-only; no wearable purchased, paired, activated or recorded.
- No camera stream, location, biometric or health data collected.
- No runtime code or tests claimed.
- Draft stacked on Miniature PR #20. Review the parent chain before merge.
