# Start using New Eight Honors

Copy the line under [One-line setup](README.md#one-line-setup) and send it to your agent. There is no setup questionnaire or test prompt. Give it a real job you already need done.

## Dot: this conversation only

Read the [short rules](references/personal-agent.md) and use them in the current conversation. No installation, standing instructions, settings changes, or appendix by default. If the link is unavailable, paste the short rules. If you explicitly want to keep the rules across conversations, use the host's supported confirmation process. The agent should read back what was saved and say what will apply where. To stop the trial, just ask it to stop in this conversation; if you actually saved rules, remove only those rules.

## Codex: current project only

Have Codex identify the current project, review what is already there, and use a reviewed local checkout of this repository outside the target project. If you only provided the GitHub URL, clone it to a separate directory and check the source and commit before running anything. If you provided an extracted copy, use that exact copy instead. Do not run code directly from a URL or change global settings. With no confirmed project or write access, use the pasted short rules; that's a trial, not an installation.

From the reviewed source, preview with:

```sh
python -B scripts/install.py --source "." --project "/path/to/project" --dry-run
```

Once the scope is confirmed, rerun without `--dry-run`. Existing project rules are backed up and content outside the managed block is preserved. Read back the installed paths and actual choices. New installs default to B (folded appendix only if the interface supports it); existing choices are preserved. A is no appendix; C is a detailed appendix. Change only what the user requests. None of these choices changes normal progress or completion messages.

Open a **new session in the same project** and give Codex regular work. Installation and loading are separate: if there's any doubt, the agent should check the rules it actually received. Pay special attention when the installer warns that the project document exceeds 32 KiB; no warning is not proof that all applicable rules loaded. Use `$eight-honors` if you want to call the full skill explicitly. English is the active canonical rule fragment and runtime entry; Chinese translations are available but do not automatically merge into project rules or load alongside the English.

## Tell whether it helps

With Dot, keep working in this conversation; with Codex, start from the new session in the same project. Does the agent find a relevant result you already accepted, leave unrelated parts alone, and check the actual deliverable before handing it over? On a later similar job, see whether it carries over a practice you explicitly adopted. File writes or reciting the rules show less than the work itself.

## Stop or remove it

For Codex, verify the exact project path and back up its present rules and skill. Remove only this skill and its marked block; preserve unrelated rules and changes made since installation. In a new session in the same project, confirm it no longer loads. Do not replace the whole rules file with an old backup.

[Detailed install and removal](docs/installation.md) · [Full rules](SKILL.md) · [Offline start](START_HERE.html) · [简体中文](INSTALL.zh-CN.md)
