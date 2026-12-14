---
name: authorship
description: Use when setting up identity or writing human authorship, copyright, or credit fields.
---

# Authorship

## The identity

The `SessionStart` hook injects a line of the form:

```
AUTHORSHIP: <name> <<email>>
```

Use that exact string wherever a work needs attribution. Include the email
whenever the field's format allows it.

If the line says `not configured`, run the `/authorship-setup` dialog before
writing any attribution field.

## No hook available

Harnesses without hook support (OpenCode) receive no `AUTHORSHIP:` line. Resolve
it yourself, in this order:

1. Read `${XDG_CONFIG_HOME:-~/.config}/mai/authorship`. If `mode=custom`, use its
   `name` and `email`. If `mode=git`, continue to step 2.
2. Run `git config user.name` and `git config user.email`.
3. If neither resolves, ask the user rather than guessing.

## Where it applies

`author` fields in package manifests, plugin metadata, copyright headers, LICENSE
files, commit authorship, README credits, and any other attribution field.

## Rules

- One identity, one spelling. Never vary the form by context.
- Never substitute an account handle, username, or nickname for the configured
  name. A handle belongs in prose - a README line, a profile link - not in an
  `author` or `copyright` field.
- Never invent an email address. If none is configured, omit it.
- Do not overwrite an existing copyright holder in a file you did not author.

## Identity setup

Configure the authorship identity for this user. This is a one-time setup; the
result is stored outside any repository and applies to every project.

## 1. Read the current state

```bash
git config user.name
git config user.email
cat "${XDG_CONFIG_HOME:-$HOME/.config}/mai/authorship" 2>/dev/null
```

If a config already exists, show it and confirm the user wants to change it
before continuing.

## 2. Ask

Present exactly two choices, with the resolved git identity substituted into the
first label:

- **Use git user: `<name> <email>` (Recommended)** - authorship follows
  `git config` at session time, so a per-repository override is picked up
  automatically.
- **Set a different name** - ask for the display name, then the email address.
  An empty email is allowed; the identity is then name-only.

If `git config user.name` is unset, say so and offer only the second choice.

## 3. Write

Create `${XDG_CONFIG_HOME:-$HOME/.config}/mai/authorship`, creating the parent
directory if needed. One key=value per line, no spaces around the `=`.

For the git option, write only the mode - the name is resolved at session time,
so storing it here would let it go stale:

```
mode=git
```

For a custom identity, write all three keys:

```
mode=custom
name=Ada Lovelace
email=ada@example.com
```

Omit the `email` line entirely when the user gave no address.

## 4. Confirm

Locate the installed hook in the pack or harness hook bundle and run it to show what will be injected from now on:

```bash
bash path/to/installed/.apm/hooks/authorship-context.sh
```

Report the resolved identity and note that it takes effect in the next session,
since the hook runs at `SessionStart`.
