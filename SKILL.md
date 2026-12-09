---
name: figma-to-android-handoff
description: Implement approved Figma designs or complete asset exports as native Android interactive demos, then deliver an installable APK, source code, and a handoff ZIP. Use for design-to-code work or screen-by-screen migration from an existing Flutter or Android demo.
---

# Figma to Native Android Handoff

## 1. Project rules

Use the approved design for layout and copy and the approved PRD or interaction map for behavior. An existing demo can serve as the migration baseline. When sources disagree, list the affected screens and decisions and pause those modules for confirmation. Render text, controls, lists, forms, and navigation with native components. Use individual image assets for icons, illustrations, and textures.

The default deliverable is an offline interactive demo. Record mocked behavior, real system capabilities, and intentionally inactive entry points. Apply project approvals to real data changes, external integrations, commercial SDKs, and publishing. Use a distinct test package ID, debug signing, and isolated test configuration. Confirm the Git plan for a new project and use the existing remote for an existing project.

## 2. Dependencies

**Before implementation, inspect the local environment and ask only about unresolved inputs or capabilities.** Tell the user to provide **an accessible Figma URL pointing to the target frames or a complete exported asset package**. Check the chosen design or extraction route, Android SDK, JDK, Gradle Wrapper, adb, and available devices. Check Flutter only when the migration baseline must be rebuilt. Record versions or tool entry points and verify they work.

Verify frame access, layer export, and original-design handoff permission separately. A complete local export can proceed without a Figma connection. If a dependency required for the chosen route is missing, explain its name, source, installation impact, and blocked step and request explicit approval before installation. If sign-in, connection, or permission is missing, identify the relevant access path. Advance work that can continue independently while waiting. See [dependency checks](references/preflight.md).

## 3. Workflow

1. Inspect the specification ZIP, record sources and design versions, and inventory screens, overlays, animations, and system surfaces. Map duplicates and conflicts and confirm the first delivery scope.
2. Pick a representative module with key states. For an approved design, proceed to implementation review using the existing design and assets. Confirm a preview when design changes or missing assets affect the visual direction.
3. Complete one interaction module per batch by default. Identify design nodes and intended dimensions, extract individual assets, inspect transparency and visible bounds, then repair and review only affected assets before integrating them into native components. Review complex animations independently before wiring them to state. Cover entry, transitions, cancellation, completion, and return.
4. Build a test APK, install it on the agreed target, and compare matching viewport sizes, screen states, and sample data. For migrations, replay the baseline interaction paths. Recheck the affected and adjacent flows after a fix.
5. Build one self-contained handoff ZIP. Verify it with `scripts/check_handoff.py`, then extract it into an empty directory and run the recipient check without access to the original workspace. Use [acceptance and delivery](references/acceptance.md) to tie source, assets, APK, and test evidence together.

## 4. Inputs

A user-supplied specification ZIP is required. A Figma URL can be paired with a ZIP containing requirements, screenshots, and frame references. A complete asset export ZIP can satisfy both requirements if it contains the specification and references. Include full-screen references, independent exports, source dimensions, display dimensions, screen mappings, and available originals.

Confirm the product name, UI language, platform, existing project, first-version scope, interactions, visual direction, device availability, and Git plan. Reuse decisions already supplied. For migration, identify the baseline version or runnable build and test data. If required inputs are missing, inventory what is present and report the affected work before implementation. A missing physical device can remain pending for candidate delivery.

## 5. Prompts

Structure repair requests around the goal, supporting evidence, changes, output, and verification. Name the exact screen, state, layer, or source path. Inspect similar components when a symptom appears across the project and verify repairs on the actual screen. See [repair prompts and examples](references/prompt-cases.md).

## 6. Acceptance

Review designs and previews, assets, implementation comparisons, emulator runs, physical-device runs, module results, final regression, and ZIP contents in that order. Record visual comparisons and tested interactions separately. Pixel equality, screen coverage, and passing test paths require separate evidence. Report pending device checks and provide the available candidate. With each APK, report scope, target environment, verified behavior, and remaining work. See [acceptance and delivery](references/acceptance.md).
