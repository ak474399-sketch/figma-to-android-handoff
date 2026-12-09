# Project handoff

Updated 2026-12-09. The public skill documentation and GitHub metadata are in English. The README documents prerequisites with installation links, required inputs, deliverables, and an example request.

Start with [SKILL.md](SKILL.md). The preflight guide covers Figma and local export routes and approval for missing dependencies. The reference guides provide repair examples and acceptance checks.

This repository contains documentation only. The skill itself requires no build, signing, or deployment credentials. Downstream app projects use their own environment and configuration.

Public repository: [ak474399-sketch/figma-to-android-handoff](https://github.com/ak474399-sketch/figma-to-android-handoff). Validation covers skill structure, English text, and relative links. Android builds and design exports are performed in the downstream project when the skill is used.

The first-run replay exposed two practical gaps. A build that works with a local cache still needs a clear dependency and approval checklist for a fresh workstation, and a handoff report needs portable inputs and commands. The preflight and acceptance guides now address both. The read-only checker verifies the manifest, required file roles, and SHA-256 values. Tested valid, tampered, incomplete, unsafe-path, and unlisted-file fixtures. Product assets and device reports stay out of this public skill repository.
