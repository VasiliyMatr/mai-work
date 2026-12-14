---
name: configuration-maintenance
description: Use when installing, compiling, auditing, upgrading or toggling agent configuration.
---

# Maintain configuration

Use toolchain-selection to resolve the project tool versions. Inspect manifests,
source primitives, lockfiles and enabled harness targets. Edit the owning source
or manifest. Regenerate managed outputs with the selected APM install and
compile commands. Run the project audit and inspect warnings and the diff.

For upgrades, check the selected release against the project pins and exercise
the affected entry points in a disposable checkout. Verify installation and
repeatability, skill discovery, compiled routes, hook payload paths, toggle
states and hookless fallbacks for each supported harness. Report any harness
that could only be inspected statically. Preserve unrelated user configuration.
