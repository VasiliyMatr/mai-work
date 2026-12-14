# First-party source inventory

APM reads this directory directly. Edit the source, run the install and compile
commands in the project README, then verify the deployed output. Hook paths
in hooks/hooks.json start at the package root.

- Language and terminology instructions set writing preferences. UserPromptSubmit
  reads the LingoFix toggle for Claude Code and Codex. OpenCode uses the same
  marker file. Create ~/.claude/.lingofix-off to disable feedback and remove
  it to enable feedback.
- The aligned-markdown-tables, toolchain-selection, context-memory and
  configuration-maintenance skills cover table formatting, project tools,
  project decisions and APM configuration.
- The authorship skill resolves the human author from the SessionStart hook or
  local configuration. The commit-preparation skill applies the saved AI
  co-author preference. Use the authorship-setup and coauthorship-setup
  commands or ask in plain language.
  A saved yes or no applies across sessions and can be changed independently
  of the human author identity.
- The `role-routing` instruction selects [workflow-roles](skills/workflow-roles/SKILL.md).
  Before each substantive design or task, `assumption-review` independently
  checks whether the work is relevant, feasible and needed. The `design`
  agent proposes options and acceptance criteria for user approval.
  The `implementation` agent executes approved tasks and `correction` makes
  focused repairs. In existing reviews, `acceptance-review` checks the actual
  work for scope, coherence, justification and quality. The coordinator gives
  `simplicity-review` and `wording-review` the relevant scenario details.

For a project-specific exception, record the user's decision in project
instructions. Source group removal also removes the associated skills, agents,
commands and hook payloads from that checkout on the next install. Keep only
hook events with a corresponding payload. Keep generated harness files out of
version control.

The generic upstream reference is
[unitrace v3.0.0-alpha](https://github.com/3a-arch-explore/unitrace/tree/v3.0.0-alpha/agents/unitrace/.apm).
