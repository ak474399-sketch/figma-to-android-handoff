# Figma to Android Handoff

A Codex skill for turning approved Figma designs or exported design assets into an installable native Android demo, with source code and review evidence in one handoff ZIP.

[What it does](#what-it-does) · [Dependencies](#dependencies) · [Install](#install) · [Required inputs](#required-inputs) · [Deliverables](#deliverables) · [Example](#example)

## What it does

- **Build a demo from an approved design.** Convert screens into native Android components and reuse authorized icons and illustrations. Review a representative flow before implementing the rest.
- **Migrate an existing demo.** Use a Flutter or Android build as a baseline, then compare screens, navigation, dialogs, and return behavior during the native migration.
- **Hand the project to another developer or coding agent.** Package the specification, original design files where available, source, assets, installable APK, and regression evidence together.

The default scope is an offline interactive demo. Agree on real device capabilities, backend integrations, and production publishing separately.

## Dependencies

Codex checks the available tools and the actual design access before implementation. It asks for approval before installing any missing required dependency.

| Dependency | When you need it | Download or source |
| --- | --- | --- |
| Codex and this skill | Required to run the workflow | [Codex](https://openai.com/codex/), [skill repository](https://github.com/ak474399-sketch/figma-to-android-handoff) |
| Git | If you use the clone command below | [Git downloads](https://git-scm.com/downloads) |
| Python | For the optional ZIP integrity checker | [Python downloads](https://www.python.org/downloads/) |
| Figma MCP or the Figma connector | If the design source is a Figma URL. Verify board reading and asset export separately | [Figma MCP setup](https://developers.figma.com/docs/figma-mcp-server/) |
| ZIP reader and image inspection tool | For local references and exported assets. Reuse tools already installed | [7-Zip downloads](https://www.7-zip.org/download.html), [Pillow source](https://github.com/python-pillow/Pillow) |
| Android SDK, Build Tools, and a compatible JDK | To build the APK. Use the versions required by the project | [Android Studio and SDK](https://developer.android.com/studio), [Eclipse Temurin JDKs](https://adoptium.net/temurin/releases/) |
| Gradle Wrapper | To run the project's Gradle build | [Gradle releases](https://gradle.org/releases/) |
| adb and an Android emulator or test device | To install, launch, and verify the APK | [Android Platform Tools](https://developer.android.com/tools/releases/platform-tools), [Android Emulator setup](https://developer.android.com/studio/run/emulator) |
| Flutter SDK | Only if you need to rebuild a Flutter baseline. An existing runnable APK can be used for comparison | [Flutter installation](https://docs.flutter.dev/install), [Flutter source](https://github.com/flutter/flutter) |

A complete local asset package can be processed without a Figma connection. When a dependency is missing, Codex reports the source, installation impact, and blocked step before asking for approval.

## Install

Clone the repository into your Codex skills directory. If the directory already contains the skill, review the existing checkout before updating it.

```bash
git clone https://github.com/ak474399-sketch/figma-to-android-handoff.git "${CODEX_HOME:-$HOME/.codex}/skills/figma-to-android-handoff"
```

Start a new Codex conversation and invoke `$figma-to-android-handoff`.

## Required inputs

| Input | What to provide |
| --- | --- |
| Specification ZIP | Required. Include the product requirements or interaction notes, full-screen references, and the target screen inventory. |
| Design source | Provide an accessible **Figma URL** pointing to the approved frames, or a **complete exported asset package** with full-screen references, individual assets, source dimensions, intended display sizes, and screen mappings. If the export ZIP also contains the specification and references, a single ZIP is sufficient. |
| Product decisions | Product name, UI language, Android target, first-version scope, key interactions, and the intended use of mocks or real system behavior. |
| Project and acceptance | Existing source if applicable, project location, Git decision, and emulator or physical-device availability. |
| Migration baseline | For migrations, provide the original version, runnable build or source, and sample data needed to reproduce the interaction paths. |

## Deliverables

| Deliverable | Contents |
| --- | --- |
| Installable test APK | Android demo with a recorded package ID, version, signing type, and SHA-256 checksum. |
| Native Android source | Project files, Gradle Wrapper, runtime assets, and build instructions. |
| Design and requirements | PRD or approved interaction specification, original design files where available, and a map from design assets to code. |
| Review evidence | Side-by-side screenshots, interaction checks, tested device details, known differences, and pending verification. |
| Handoff ZIP | A single archive containing the source, APK, design and verification materials, with `PROJECT_HANDOFF.md` as the entry point. |

### Verify a received ZIP

From the skill directory, run `python3 scripts/check_handoff.py PATH_TO_HANDOFF.zip` with Python 3.8 or later. The checker verifies the contents and hashes from the handoff manifest. Open `PROJECT_HANDOFF.md` after extraction for the build and interaction replay steps.

## Example

> Use $figma-to-android-handoff to build an English-language Android demo. I have attached the specification ZIP and included a Figma link to the approved frames. Check design access and Android build dependencies first. Ask before installing anything missing. After implementation, compare screens and interactions, then deliver the APK and one ZIP with source, design files, requirements, and test evidence.

See the [workflow](SKILL.md), [dependency checks](references/preflight.md), [repair examples](references/prompt-cases.md), and [acceptance checklist](references/acceptance.md).
