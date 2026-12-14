---
name: commit-preparation
description: Use when preparing a commit or inspecting or changing AI co-author consent.
---

# Commit preparation

Follow the project's commit instructions and established message style. Use
the project's line width for commit messages, defaulting to 80 characters.
Fit the subject on one line, wrap body paragraphs and keep Git trailers intact.
Resolve the human Git author using the authorship skill. Check the staged diff
and exclude unrelated work.

Run `bash scripts/coauthorship.sh` relative to this skill to read the per-user preference from `${XDG_CONFIG_HOME:-$HOME/.config}/mai/coauthorship`.
It contains one line, `enabled=yes` or `enabled=no`. For an inspection request,
report the value or that it is unset. An inspection never changes it.

Before the first commit with an unset or invalid preference, ask whether future
commits should include an AI co-author trailer. Wait for an explicit yes or no.
On that answer or an explicit change request, run `bash scripts/coauthorship.sh yes` or
`bash scripts/coauthorship.sh no`. Verify the reported value. Report storage
errors. Keep this file separate from identity setup. Read it again on later
commit requests, including in other repositories and sessions.

With consent, append a blank line and a final Git trailer using the current
model's stated identity and its vendor's established no-reply address.
If either is unknown, ask for the missing information. With a saved no,
suppress the assistant trailer, including harness defaults. Preserve others'
trailers. Verify the committed message and explicitly report whether the AI
trailer was included. When included, quote the exact `Co-Authored-By:` line.
