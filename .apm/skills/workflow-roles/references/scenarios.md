# Evidence for common scenarios

## Review briefs

- During brainstorming, compare options and their support costs. Clarify
  ambiguous terms that change the options.
- For a design, check whether each abstraction serves a present need and
  whether readers can identify the required behavior.
- For code, inspect control flow, names, indirection and test readability.
  Check terminology across code, comments, diagnostics and documentation.

## Task evidence

- Focused change: Trace the normal entry point and callers. Choose the smallest
  coherent edit that satisfies the request and preserves unrelated user work.
- Behavioral tests: Name the defect the test would catch. Drive a representative
  input through the public surface and derive the expected result independently.
  In rejection cases, keep unrelated inputs valid.
- Structural checks: Check a declaration or format directly only when its
  structure is itself required. Avoid assertions about private layout or counts.
- Synchronization: Establish the relevant state with observable events or a
  barrier before asserting ordering. Sleeps and repeated runs cannot establish
  that ordering. Preserve failure coverage and diagnose flaky results.
- Documentation: Explain the decision, setup or guarantee a reader needs.
  Remove comments that narrate syntax. Keep a small feature proportional to
  the rest of its document.
- For verification, the author runs the ordinary suite and reports the
  revision, command and observed result. Reviewers check that evidence.
  Never weaken assertions or rerun until green to substantiate a claim.
