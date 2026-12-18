# Install, update, and remove New Eight Honors

Start with the [one-line setup](../README.md#one-line-setup). This guide is for a project agent that's already configured. For a one-off trial, paste the [short rules](../references/personal-agent.md) into the current conversation.

## Preview and install

Use Python 3.9+ (no extra libraries). In the root of a reviewed local checkout, inspect [the installer](../scripts/install.py). Choose an existing target project root, separate from the source:

```sh
python -B scripts/install.py --source "." --project "/path/to/project" --dry-run
python -B scripts/install.py --source "." --project "/path/to/project"
```

Run the second command only after the first shows the intended project, paths, and choices. The preview writes nothing and is not a line-by-line diff. The installer does not fetch code. Run `python3` instead if that's the interpreter available.

The installer copies English and Chinese runtime files to `.agents/skills/eight-honors`, backs up the existing `AGENTS.md` in a timestamped directory under `.eight-honors-backups/`, and inserts or updates one `EIGHT-HONORS:START/END` block. It preserves rules outside the block, the UTF-8 BOM, and existing line endings. Read back the actual paths and choices. Protect the backups as private project data; do not upload them.

English is the canonical active fragment and `SKILL.md` is the runtime entry. The Chinese [fragment](../references/AGENTS.fragment.zh-CN.md) and [skill text](../SKILL.zh-CN.md) are translations for readers; Codex does not automatically merge or read them in addition to the canonical files.

## Settings

Leave the options out to preserve existing choices. A new install uses the defaults below. If changing an option, put the same explicit value on the preview and install commands. `--configure` starts the optional interactive installer; ordinary one-line setup doesn't need it.

| Option | Values |
| --- | --- |
| `--report-mode` | `folded` (new-install default; no appendix if folding is unsupported), `concise` (no appendix), `full` (detailed end appendix), `milestones` (existing milestone/end reporting choice) |
| `--quota-mode` | `auto` (default), `subscription`, `api`, `off` |
| `--tone` | `direct` (default), `neutral` |
| `--five-hour-closeout-percent` | Five-hour equivalent closeout reserve; default 30, against the lower of the five-hour percentage and six times the weekly percentage. |

The managed block records the active project choices, including the reserve as `five_hour_closeout_percent`. Legacy Chinese headings remain readable to the installer. If you edit a supported value by hand, rerun the installer without preference flags to synchronize the adjacent rule text, then start a new session. Put your own project rules outside the block.

## Check what the new session loads

Start a **new session in the same project**. Ask for normal work, not a special test. If the rules seem absent, have the agent verify what it actually loaded before asking you to reinstall. `$eight-honors` explicitly selects the skill. The installer warns when the resulting project document exceeds 32 KiB, Codex's default limit. The real budget includes merged documents and depends on `project_doc_max_bytes` and applicable files such as `AGENTS.override.md`; no warning does not guarantee a complete load. See [Codex documentation](https://learn.chatgpt.com/docs/agent-configuration/agents-md).

For Claude Code add `--agent claude` to use `.claude/skills/eight-honors` and `CLAUDE.md`; its invocation is `/eight-honors`. Installer paths and merging are tested; actual Claude session loading isn't verified. Quota helpers are for Codex.

## Update and remove

Rerun the installer to update a managed installation. Upgrades from either earlier managed layout keep exact existing choice values. The old installer cannot directly downgrade this bilingual layout; use verified private backups or the removal steps below instead. It won't silently overwrite edited or unknown skill files or damaged/duplicate rule markers, and it stops at unsafe symlink/junction paths or a same-directory override. If you have unmarked custom rules, compare and reconcile rather than appending duplicates. The writer locks files and restores prior content on handled failures; after an interruption, check for an active process and any recovery path before touching its lock. Unmodified runtime cache files the installer recognizes don't prevent updates.

For a manual skill-only installation, clone into `.agents/skills/eight-honors`. If you want project instructions too, merge the [canonical fragment](../references/AGENTS.fragment.md) separately. A manual clone lacks the installer's ownership record; inspect changes before migrating it or pulling with `git pull --ff-only`.

To remove a managed install, verify the absolute project path, rule file, and actual skill directory. If there are custom edits or unknown files, identify what must be kept before removing anything. Privately back up the current rules and skill; remove just the skill directory and its managed block. Read back what's left and verify the absence in a new session. Do not restore an old entire rules file over changes written since install. The operation does not affect a separately installed user-level copy.

The project installer does not change global configuration. For a separately authorized manual user-level setup, Codex uses `~/.agents/skills` and `$CODEX_HOME/AGENTS.md` (normally `~/.codex/AGENTS.md`); back up and avoid duplicating rules across scopes.

[简体中文](installation.zh-CN.md)
