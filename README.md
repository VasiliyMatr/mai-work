# mai

My AI configuration: skills, instructions, MCP servers, and tooling for agentic
coding across Claude Code, Codex, and OpenCode.

Author: Vasilii Matrenin <vasiliymatrenin@gmail.com> -- GitHub
[@VasiliyMatr](https://github.com/VasiliyMatr)

Everything is declared once in [apm.yml](apm.yml) and compiled to each harness
by [APM](https://microsoft.github.io/apm).

## Integration

Add [mai-work](https://github.com/VasiliyMatr/mai-work) as an APM dependency
from any project:

```yaml
dependencies:
  apm:
    - VasiliyMatr/mai-work
```

Pin it like any APM dependency -- by tag, branch, or commit:

```yaml
dependencies:
  apm:
    - VasiliyMatr/mai-work#main
```

Then `apm install` deploys the manifests and `apm compile` regenerates
`AGENTS.md` / `CLAUDE.md` for the project's harnesses.

### Migrating an existing AGENTS.md or CLAUDE.md

If the project already has hand-written `AGENTS.md` / `CLAUDE.md`, move that
content into an APM instructions primitive instead of keeping it at the root:

```yaml
name: my-project
includes: auto                        # consent to publish local .apm/ instructions
dependencies:
  apm:
    - VasiliyMatr/mai-work
```

Move the content to `.apm/instructions/project.instructions.md`:

```markdown
---
description: Project-specific conventions.
---

# Project conventions

- Run the tests before committing.
```

`apm install` deploys the instruction to each harness and `apm compile` folds
it into the generated `AGENTS.md` / `CLAUDE.md` together with mai's rules,
replacing the hand-edited root files.

To keep hand-written sections in `AGENTS.md` that APM must not touch, use
managed-section mode instead:

```yaml
compilation:
  agents_md:
    mode: managed_section
```

APM only rewrites the block between the `<!-- apm:start -->` and
`<!-- apm:end -->` markers, leaving everything else intact. The file must
already exist and contain both markers exactly once before the first managed
compile; missing or duplicate markers raise an error.

## Configuration

First-party instructions, skills, agent definitions, commands and hooks live
in [the source inventory](.apm/README.md). Edit those sources and regenerate
the harness files. APM 0.40.1 deploys the project to Claude Code, Codex and
OpenCode. The lockfile records dependency revisions and deployed content.

```bash
apm compile --local-only
apm install --frozen
apm compile
apm audit --ci
```

Compile local instructions first on a fresh checkout. APM uses the compiled
file to decide which Claude rules to deploy during frozen replay.

After intentionally changing a source or dependency, use `apm install --no-frozen`
to refresh the lockfile before the frozen replay. Use the paths reported by the
installer to inspect the generated configuration.

## Dependencies

- Superpowers 7.0.2 supplies the development workflow. The manifest selects
  its individual skills because the root package includes hooks intended for
  other runtimes. The harnesses list installed skills and their descriptions
  so agents can select a skill for the task.
- Caveman 5.1.0 is a native Claude plugin. Trust the project in Claude Code
  and reload plugins after installation. Native loading depends on the harness
  and session mode.
- Serena supplies semantic navigation and project memories. Install the
  executable on your PATH with `uv tool install -p 3.13 serena-agent==2.1.0`.
  The same stdio launch configuration serves all three harnesses.

## Migrating from local packs

The three `./packs/...` manifest entries have been replaced by root primitives.
Remove those entries when updating an existing checkout. If a pack was
disabled locally, carry that choice forward before installing the new revision.
In a customized checkout omit its source group using the [inventory](.apm/README.md) and
remove the corresponding event from `.apm/hooks/hooks.json` if present.
Run install, preview the orphaned packages with `apm prune --dry-run`, and
use `apm prune` to retire the old owners. Reinstall and compile. If APM
flags a generated skill with no deployment receipt, compare it with the old
package, back it up outside the checkout, and retry. A consuming project
can specify workflow overrides in its own instructions. For day-to-day
LingoFix and trailer preferences, use the user controls in the inventory.

## License

MIT -- see [LICENSE](LICENSE).
