# Acceptance and delivery

## Evidence templates

- Scope row — ID, page or state type, design node and version, scope decision, implementation path.
- Asset row — source file and node, resource name, intrinsic and display sizes, alpha check, code path, and screens using it.
- Visual comparison row — state ID, reference version, reference and candidate screenshots, device settings, observed differences, and verdict.
- Interaction row — ID, sample data, action, expected destination and data changes, actual result, evidence, and defect status.
- Installation row — package ID, version, signing type, SHA-256, device and OS, installation result, and launch result.

## Acceptance sequence

1. Confirm the representative design and module inventory, including empty, result, and overlay states. Review asset sharpness, background, and edge behavior at the intended size. Reopen only the checks affected by revisions.
2. Compare implemented pages with matching device settings, language, input data, and state. Label whether reference images were captured for this comparison or came from the archive. Describe observable differences and their location.
3. Install the candidate APK on the emulator. Test cold start, onboarding, system bars, keyboard, primary paths, cancellation, and return. Use each module's scope to drive permission denial, empty data, errors, retries, and animation lifecycle checks. Record screenshots, logs, and pending paths.
4. Use a physical device to review touch, scaling, drag gestures, permissions, keyboard, upgrade installation, and previously reported issues. If a device or authorization is unavailable, record the check as pending. Record user sign-off separately from automated checks.
5. Regress cross-module paths, cancellation, failures, repeated actions, and state persistence. Match the handed-off APK to the installed candidate. Use `aapt`, `apksigner`, `adb`, and SHA-256 when verifying identity and signatures. After a rebuild, recheck identity and affected behavior. Report screen and overlay counts separately from screenshots and test paths.

## Handoff ZIP

| Location | Contents |
| --- | --- |
| `PROJECT_HANDOFF.md` | Start here. Include product version, build and run commands, verified environments, remaining work, deployment state, and safe references for any required credentials. |
| `PRD.md` or approved specification | Scope, routes, behavior, state transitions, and sample data notes. |
| `design/` | Original design files that can be shared, frame references, and source versions. If original files are restricted, include authorized access instructions, the contact, available substitutes, and the missing items. |
| `source/` | Native project, Gradle Wrapper, build declarations, runtime assets, and a map from design nodes and exports to code references. |
| `apk/` | The validated APK and SHA-256. Explain the purpose of any separate review build. |
| `verification/` | Screenshot index and images, interaction checks, runtime logs, and remaining differences. |

Extract into an empty directory and check archive integrity, relative paths, resource references, and the screenshot index. Verify the build entry point from the extracted source when the environment is available. Match the APK against the verified candidate and checksum. Public archives exclude secrets, private signing material, production settings, personal information, and assets without permission to share.

## Recipient replay

Use only the exported ZIP and its stated prerequisites for the recipient check. Build from a clean extraction outside the original workspace. Include exact commands for the tested build variant, device selection, APK installation, and regression entry point, plus test APKs when they are needed for replay. Keep paths in reports relative to the ZIP. If a report generator or test needs baseline frames, a screen inventory, or a fixture, include those inputs or give a verified acquisition path.

Separate the timestamp of a baseline image from the current run. Record the scope separately for fresh versus archived reference images, live interaction assertions, platform-specific paths, skipped states, and physical devices.

For a machine-readable check, put `HANDOFF_MANIFEST.json` at the ZIP root. List every file except the manifest itself, using its relative path, SHA-256 of the original bytes, and role. Required roles are `handoff`, `specification`, `source`, `asset_map`, `apk`, and `verification`. Use `original_design` if included or a nonempty `original_design_access` field with access instructions and the gap. Other files can use descriptive roles. For example, an entry has the shape `{"path":"PROJECT_HANDOFF.md","sha256":"ACTUAL_SHA256","role":"handoff"}`.

From an installed skill directory, run `python3 scripts/check_handoff.py PATH_TO_HANDOFF.zip`. The script reads archive entries and verifies manifest coverage and hashes. It does not build the source, run the APK, verify design access, or open the replay report. Do those checks separately.

## Timing-sensitive checks

For steady screens, wait for a visible control that identifies the target state instead of relying on a fixed sleep. Use the defined dismiss action when testing an explicit Cancel button. Test Android system Back separately, including cases where the keyboard may consume the first press.

A transient splash or progress state can finish while the test framework waits for the UI to become idle. Record a missed frame separately from a failed launch. Test normal completion with the actual timer. If deterministic sampling or a pause is needed to test a mid-animation action, keep it in the test harness, label the evidence, and also run the production-timing path. Verify cold-start screen evidence independently of the main interaction suite.
