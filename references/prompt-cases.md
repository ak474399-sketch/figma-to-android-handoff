# Repair prompts and examples

Capture the current behavior and name the affected screen, component, and state. Replace the example objects with real project references.

| Problem | Copyable prompt | Acceptance example |
| --- | --- | --- |
| Design sources disagree | Compare the same entry point in both designs and the approved PRD. List differences in labels, actions, and return targets. Ask about any unresolved decision. | Two versions lead to different screens. Record the chosen destination and design node. |
| Shapes or visual hierarchy drift | Inspect this asset group for silhouette, recognition, material, and hierarchy. Identify and repair affected assets. | Compare updated icons at their real display size using the same card layout. |
| Transparency, resolution, or visible bounds are wrong | Check the source size, alpha channel, visible bounds, and runtime scaling across the group. Inspect edges on light and dark backgrounds. Export again from available source layers. | A transparent export removes the visible edge box on a dark background. Confirm the asset at its actual display size. |
| Bottom action or keyboard overlaps content | Capture the control, system bars, and keyboard. Inspect other instances of the same component and then tap the last action after the fix. | Open the longest sheet and tap its last row under both gesture and three-button navigation. |
| Results screen returns to the wrong place | Compare the route specification and actual navigation stack. Exercise Close, system Back, and returning from preview. Record the destination for each. | Closing the result opens Home. Returning from preview first reaches the result. |
| System capability is unavailable | Exercise the action on devices with and without the capability. Follow the approved behavior and check for crashes or unexpected navigation. | Scanning opens on a supported device. An unavailable scanner leaves the user on the current screen. |
| Animation and state get out of sync | Use normal timing to test entry, completion, cancellation, and background return. Capture a separate intermediate frame if needed. | Cancel and resume conversion, then verify the completion event adds exactly one result. |
| Black screen at launch | Install the identified APK and capture startup through the first screen in light and dark modes. Record versions, device, and logs, including any reproduction on the reported model. | Check fresh install, upgrade, and returning after permissions. Record whether a black frame was observed in each case. |
| Screen and interaction differ | Capture both versions with matching device settings, language, test data, and screen state. Compare layout separately from navigation and control behavior. | Screens align by layout, while the keyboard appears at different times. Record the observed difference. |
