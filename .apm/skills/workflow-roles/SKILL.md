---
name: workflow-roles
description: Use when assigning design, implementation, correction or review work in a project or Superpowers workflow.
---

# Assign roles within the current stage

The coordinator owns routing and decisions. Give each agent the original
request, approved constraints, stage, scope, revision, relevant evidence and
expected result. Include only the applicable [scenario guidance](references/scenarios.md).

## Before work

Before each substantive design or task, dispatch a fresh, independent
`assumption-review` agent, even when the coordinator sees no uncertainty.
Provide the proposed approach when available. Let the reviewer identify
premises independently of the author's concerns. Resolve findings that
affect the approach before assigning the work. Routine mechanical edits
can proceed directly.

1. During brainstorming, present viable options and support costs to the user.
   Use `simplicity-review` or `wording-review` for a specific trade-off.
2. Assign proposed behavior and acceptance criteria to `design`. Obtain user
   approval before writing-plans.
3. During writing-plans, consult project memory and toolchain guidance. Record
   prerequisites, owned files and an observable check per task.
4. At plan handoff, explain that both execution methods include independent
   assumption review before substantive tasks. In subagent-driven-development,
   assign each approved task to `implementation` and review each result.
   In executing-plans (Native), implement inline and review the combined
   result at the end.

## Review and verification

Use `acceptance-review` for existing design, plan, task and final reviewer
assignments. Supply the actual artifact or diff, including new files, and
verification evidence. Include relevant simplicity and wording checks in
the brief. Judge quality and compliance independently.

Adapt the Superpowers builder check to report acceptance findings and both
judgments alongside open planning questions in the same pass. A complete
design can still exceed the agreed scope.

Carry the project scope rule into the plan's Review Focus, reviewer briefs
and decisions on findings. For example, a failing import in a supported
reader warrants investigation. A hypothetical future reader alone cannot
justify a compatibility mode.

At verification-before-completion, run the acceptance checks on the combined
revision. Invoke finishing-a-development-branch only after every blocking
finding is resolved or the user explicitly accepts the exception.

If delegation is unavailable, run the checks as a separate read-only pass
and disclose that independent review was unavailable.

## Act on findings

- **Accept** when the applicable checks pass. Keep preferences advisory.
- **Repair** a focused issue with `correction` and recheck the affected work.
- **Redesign** with `design` and obtain user approval for changed behavior.
  Assign substantial rework within approved behavior to `implementation`.
- **If blocked**, identify the missing input or decision, its owner and the
  condition to resume. Continue independent work.

Allow two focused repair attempts per finding. If it persists, redesign or
surface the unresolved decision. Resume at the affected stage. Never park a
blocker to declare a task or branch complete.
