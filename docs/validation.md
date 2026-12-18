# Validation and reproducibility

[简体中文](validation.zh-CN.md)

The behavior checks for this version are separate from the October 2026 Codex archive.

## What this version showed

In an isolated project, installation, upgrade, removal, and Codex skill discovery were checked. In the first live run, Codex appended the eight-point recap before reading the homepage, then again when it reported that the file could not be read. Neither the installer text for the default folded mode nor the reporting reference clearly distinguished opening and progress messages from the delivery report.

After the rules were revised, a new session with the same task sent ordinary opening and blocker messages without the recap. The local tools failed to open the candidate files in both runs, including through a second host-permitted read-only route. This establishes a change in those messages, not a completed homepage review, successful delivery, user acceptance, or behavior across models.

The removal check preserved pre-existing rules, rules added after installation, and a neighboring skill. An unrecognized file inside the managed directory stopped removal. No existing user project was modified, and the unreleased candidate was not accessed through the public activation line. With project instructions already exceeding Codex's default combined instruction limit, preflight warned without writing and installation warned while preserving the original rules. Actual loading still depends on host configuration and the session.

## Installation, loading, and delivery are separate checks

- **Installation:** Check what was written, whether prior instructions survived, and whether repeated installation stays clean.
- **Loading:** Check which rules the target host or next session actually uses. Availability does not establish compliance.
- **Delivery:** Use a real task already assigned in ordinary language, without a special evaluation prompt. Check whether the agent found the right prior work, made routine decisions, and inspected the result through the user's actual entry point. Count preventable restatements, progress chases, routine decisions handed back to the user, and obvious problems the user had to spot first. Necessary authorization, missing facts, and choices only the user can make do not count as rework. Repeat with a different real task before claiming the practice carried over. Record missing evidence rather than asking the user to run a separate exercise.

When revisiting an old assignment, use only what was known at the time. Separate what the agent did, what the new rule asks for, and what still needs live evidence. For a release, recheck affected host behavior, retained and newly adopted preferences, and the real delivery entry point. For page revisions, open the reference the user specified and inspect the actual result at a comparable width. Record the host, environment, method and fallback. Record user acceptance separately.

## October 2026 Codex archive

These are historical checks, not results of the current version. See the [detailed Chinese archive](validation.zh-CN.md#旧版-codex-的验证档案2026-年-10-月), the [English Codex history](../CODEX_HISTORY_EN.md), and the [archived public work record](https://github.com/Cyh29hao/new-eight-honors-skill/blob/9c9944e7e19b7f51a56caa9d135e2bb7fd3324ec/docs/examples/real-work.md).

- The October release recorded 64 passing tests across quota/handoff and installation. A signed-in CLI was queried, but the platform's out-of-quota rejection was not tested by exhausting an account.
- The reporting and handoff examples came from the same October 29 course-checking project. The rendered visuals are reconstructions, not native screenshots or a comparison across models. They do not establish quota savings or automatic continuation.
- Temporary-project tests covered remote first installation, zero-write preview, preservation of existing rules, and local repeat installation. Codex App Server returned the skill as enabled at repository scope. Remote repeat downloads were intermittently blocked by certificate verification errors before any write; the successful local rerun does not establish remote stability.

## Maintainer checklist

1. In a temporary project with pre-existing rules, verify those rules, the backup, and a single managed block after install and reinstall. Verify that `--dry-run` writes nothing.
2. Try the entry point for the exact release being delivered and verify what the next session reads. For unreleased work, use the explicit local candidate rather than a previous public release.
3. Check one already assigned real task against the delivery criteria above; a recap or a test count is not a substitute for the result.
4. For long tasks, check quota and handoff separately. Automatic recovery requires observed host scheduling and triggering.

There is no validation of cross-model success rates, Claude Code sessions, or automatic wake-ups. The installer does not install a scheduler, and reading a handoff does not start a task.
