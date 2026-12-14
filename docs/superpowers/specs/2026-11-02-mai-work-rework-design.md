# mai-work rework design

Approved for implementation.

## Organization

Use the generic guidance from [unitrace v3.0.0-alpha](https://github.com/3a-arch-explore/unitrace/tree/v3.0.0-alpha) to modernize mai-work and
leave language-specific engineering and product policy in consumers. Consolidate
packs under `.apm/{instructions,skills,agents}`, with shared references and thin
harness adapters. Keep generated files ignored and useful feature toggles.

Instructions provide only essential preferences and routing. Skills contain
on-demand procedures; agents perform scoped work with explicit inputs, outputs,
and permissions. One canonical contract per feature; no repeated policy in
instructions, prompts, and adapters. Retain APM and Superpowers, keeping role
contracts reusable by future custom workflows.

## First-party features

| Feature                       | Type        | Change and responsibility |
| ----------------------------- | ----------- | ------------------------- |
| Language preferences          | instruction | Match the user's language; any language is welcome, with no language-specific examples. Keep English/ASCII artifact rules. |
| Workflow routing              | instruction | Select applicable skills and agents. Respect user authorization and workflow overrides. |
| Authorship                    | skill       | Resolve the configured human identity without inventing attribution. |
| Commit preparation            | skill       | Follow project instructions and established commit style. Ask for AI attribution once per user and persist the choice across sessions. Every commit handoff explicitly mentions whether `Co-Authored-By` was included and shows it when included. |
| LingoFix                      | skill       | Optional, brief language feedback under its existing toggle. |
| Aligned tables                | skill       | Fill padded columns with separator dashes and alignment colons. Keep at least three dashes. A guarded final column uses the heading length for its dash count. |
| Toolchain selection           | skill       | Use project-required tools/versions; otherwise ask the user. Remember supplied choices and versions; recheck when project requirements change. |
| Context memory                | skill       | Read/update relevant Serena memories: decisions, toolchain choices, constraints, corrected terms, and source links. Replace stale entries; retire tiered glossary promotion. |
| Configuration maintenance     | skill       | Install/compile/audit, generated ownership, harness coverage, feature toggles, and upgrades using the selected toolchain. |
| Assumption review             | agent       | Independently test consequential assumptions from the user and agents. Check relevance, feasibility and need. |
| Design                        | agent       | Propose behavior, alternatives and observable acceptance criteria for user approval. |
| Implementation                | agent       | Execute and verify approved tasks. Preserve user work and report conflicts before changing behavior. |
| Correction                    | agent       | Verify findings and make focused repairs within the approved design. |
| Acceptance review             | agent       | Check the actual artifact against the original request, approved scope and criteria. Assess coherence, justification and quality. |
| Simplicity/readability review | agent       | Assess abstraction costs, clarity and test readability. Show a simpler alternative that preserves requirements when rejecting complexity. |
| Terminology/wording review    | agent       | Check terms, essential information, comments and document-wide proportionality. Small features must not dominate concise docs. |

Generic unitrace guidance becomes scenario references used by these roles:
focused changes, observable behavioral tests, minimal structural checks,
deterministic synchronization, meaningful documentation, and verified claims.
No weakened tests or rerun-until-pass. Backport from current `.apm/` and historical
pre-`e8a9239` role contracts, applying newer unitrace refinements first.

## Unified roles in Superpowers

The coordinator supplies the request, constraints, exact revision, scope and
relevant scenario guidance. Each agent returns evidence, findings and the next
action. Use `simplicity-review` and `wording-review` for specific questions
across brainstorming, design and implementation. Keep the existing Superpowers
review stages without adding rounds. If delegation is unavailable, perform the
checks inline and disclose the lack of independent review.

1. **Choose a direction.** Before each substantive design or task, the
   coordinator invokes `assumption-review` even when the approach seems clear.
   Test only claims that could change the decision or outcome. An inferred
   requirement warrants more work only when evidence shows a concrete
   consequence of omitting it. Respect the user's reaffirmed intent.
2. **Approve the design.** The `design` agent compares viable options and their
   costs, identifies affected consumers and proposes behavior and acceptance
   criteria. When the workflow calls for a draft reviewer, use
   `acceptance-review`. The user approves the design before planning.
3. **Plan the work.** Using the selected toolchain and relevant project memories,
   the coordinator records each task's prerequisites, owned files, and observable
   acceptance check. A task is ready when its required inputs and interfaces
   are settled.
4. **Execute ready work.** After the task's assumption review, give
   `implementation` the approved task, prerequisites, files and acceptance
   checks. Follow the selected workflow for delegated or inline execution.
5. **Check the result.** Where the workflow assigns a task reviewer,
   `acceptance-review` examines the actual diff, new files and check results
   against the approved task. In `executing-plans`, the reviewer checks the
   combined result at the end. Weigh simplicity and code quality independently.
   Resolve demonstrated blocking findings before accepting the affected task.
6. **Verify and finish.** At final review, `acceptance-review` checks the
   combined diff against the approved design. Run the build and acceptance
   checks on that revision. Resolve blockers before handing off through branch
   finishing. Apply commit preparation whenever a commit is made.

```text
accepted         -> next stage
repair           -> correction -> re-review
redesign         -> design -> user approval -> implementation -> re-review
blocked          -> missing evidence/user decision -> resume
```

Findings require location, evidence, impact and a proposed fix. Suggestions
are nonblocking. Assign focused fixes to `correction` and substantial rework
within the approved design to `implementation`. Bound repair loops, then
redesign or surface the unresolved decision. Record user exceptions. Resolve
blockers before completion, even when Superpowers allows deferral. Integrate
through routing and briefs. Use minimal versioned source overrides only where
required. Never edit generated upstream files.

## Third parties and validation

Release review, 2026-12-10. These are proposed validation targets. Their
compatibility with this project still needs testing.

- **Serena 2.1.0 is the security priority.** The manifest invokes Serena from
  PATH. The local 1.6.1 predates fixes for code execution during project
  activation. Verify MCP startup and Markdown memories across the three harnesses
  on 2.1.0. Account for its GPL-3.0-or-later license; evaluate REPL separately.
  [Changelog](https://github.com/oraios/serena/blob/v2.1.0/CHANGELOG.md),
  [prompt rendering advisory](https://github.com/oraios/serena/security/advisories/GHSA-pp25-4cg4-qcr9),
  [symbol cache advisory](https://github.com/oraios/serena/security/advisories/GHSA-pp6p-xvxf-8hhx).
- **APM 0.40.1 is the first tooling trial.** It fixes frozen installs when a
  local skill overrides a dependency skill with the same name. Replay that case
  on a clean checkout and compare generated harness files before retiring workarounds.
  [Release notes](https://github.com/microsoft/apm/releases/tag/v0.40.1).
- **Superpowers 7.0.2** adds bootstrap and task-selection fixes. The previous manifest
  pinned 6.2.0. Exercise task review, task dispatch, and an unresolved blocker
  against the proposed overrides before adopting the new major version.
  [Release notes](https://github.com/obra/superpowers/releases/tag/v7.0.2).
- **Caveman 5.1.0** merits a Claude-only trial against the 1.9.1 pin. Check
  handoffs, raw code output, target isolation, and project commit conventions.
  [Release notes](https://github.com/JuliusBrussee/caveman/releases/tag/v5.1.0).
- **RTK 1.3.0** is a candidate for shared usage guidance. Check filtered and
  raw output and, where enabled, rewrite-hook approval handling.
  [Release notes](https://github.com/rtk-ai/rtk/releases/tag/v1.3.0)
  and [permission advisory](https://github.com/rtk-ai/rtk/security/advisories/GHSA-7gxq-fvfc-g327).
- [Promptfoo 0.127.0](https://github.com/promptfoo/promptfoo/releases/tag/0.127.0)
  ([coding-agent evaluation guide](https://www.promptfoo.dev/docs/guides/evaluate-coding-agents/)):
  optional regression runner for reviewer prompts. Run both reviewer versions
  against the same two diffs, one with a known defect and one correct control.
  Score whether each reports the defect and accepts the control. Start with
  hand-checked examples; adopt the runner when repeated comparisons justify it.

Consolidate/backport, validate selected upgrades, integrate roles, then memories.
Check clean install, repeatability, compile/audit, hooks, and routing across
Claude Code, Codex, and OpenCode. Exercise rejection/rework, justified-complexity
acceptance, terminology drift, oversized docs, user exceptions, project commit
styles, remembered toolchains, and table formatting. Measure missed defects,
false positives, and review cost. Verify language-neutral guidance and attribution
consent persistence, explicit trailer reporting, and user preference changes.
