# Codex quota closeout and recovery

[简体中文](quota-and-recovery.zh-CN.md)

Identify the service actually in use. For ChatGPT, read the relevant plan limits. For API or routed services, use the provider's actual budget or the user's limit. The eight principles, milestone checkpoints and readable handoffs apply in either case.

| Mode | When to use it |
| --- | --- |
| `auto` | Verify the CLI account and effective route in this workspace before choosing; available on initial setup |
| `subscription` | Using a ChatGPT plan; still verify the active route and account |
| `api` | OpenAI API, third-party API or proxy; skip plan queries and close out against the service budget |
| `off` | Save milestones and handoffs only; the user manages the budget |

Choose `api` explicitly for API or proxy use and update the project preference if the connection changes. A standalone CLI and host overrides may differ; use the actual route. An old Plus login doesn't tell you the current proxy's balance.

The default 30% reserve reflects the author's Plus use: leave time for someone to review the first result, give feedback and make a few revisions. It is neither a platform requirement nor a tested optimum. The user may choose a different threshold, such as 10%.

“Automatic closeout” means the agent reads usage and takes the agreed steps to save, check and report, using an available CLI and agent. It isn't a host-level request interceptor. The [official usage guidance](https://learn.chatgpt.com/docs/pricing) describes ongoing turns continuing after the limit is hit, rather than necessarily stopping at the threshold. A reserve also leaves space for human review and revisions.

## Requirements and shortest command

Python 3.9+ with only the standard library. Plan lookup requires a signed-in Codex CLI supporting `app-server --stdio` and read-only account, config and rate-limit interfaces. API mode and checkpointing work independently. `CODEX_CLI_PATH` can point to the CLI. Run this from the installed skill directory:

```sh
python scripts/check_codex_quota.py --quota-mode auto --json
```

From the project root, use `.agents/skills/eight-honors/scripts/check_codex_quota.py`. Plan lookup uses `account/read` to verify the account, `config/read` for the effective provider, then `account/rateLimits/read`. Output retains only allowlisted metadata. There is no need to read authentication files or secrets. See the [official App Server documentation](https://learn.chatgpt.com/docs/app-server).

| Result | Meaning | What the agent should do |
| --- | --- | --- |
| `OK` / exit 0 | The identified five-hour and weekly windows have enough left | Continue in small stages; recheck at milestones |
| `CLOSEOUT` / 10 | The lower five-hour-equivalent remainder is at or below the reserve (30% by default) | Don't start a long step; save, do minimal checks and report what's unfinished |
| `UNKNOWN` / 20 | No CLI, no valid window, timeout, or unsupported data | Say it's unavailable; check visible Usage or `/status`, save early, and don't invent a balance |
| `NOT_APPLICABLE` / 0 | API or manual budgeting applies, with no plan windows | Use the actual service budget; exit 0 means routing worked, not that the budget is sufficient |

Run `python scripts/check_codex_quota.py --quota-mode api --json` in API mode without CLI or account lookup. `admit --quota-mode api` returns `UNMETERED`, with expected consumption and balance both `null`; plan work against the actual service budget and checkpoint in stages.

The default reserve compares five-hour-equivalent headroom: `effective = min(five-hour remaining %, weekly remaining % × 6)`. The default is 30%; the user's new threshold takes precedence. For example, 2% of the weekly window counts as 12% of the five-hour window. This is the author's budgeting convention; raw balances and reset times are preserved. `weekly_notice` retains the original weekly notice. Closeout and admission use the equivalent remainder, and cost estimates use five-hour percentage units. The script matches `windowDurationMins` to 300/10080 minutes; unknown durations aren't treated as five hours. Only older responses with no duration use traditional primary/secondary positions.

```sh
python scripts/check_codex_quota.py --quota-mode subscription --five-hour-closeout-percent 25 --json
python scripts/codex_quota_workflow.py admit --quota-mode subscription --estimated-percent 8 --five-hour-closeout-percent 25
```

25 and 8 are example arguments. Use them only if the user chooses a new threshold and there's a credible conservative cost estimate. Don't lower the threshold or invent costs to keep working. `admit` reads live usage each time; `SPLIT` means planned work would consume the reserve, so split the stage. Estimates aren't guarantees.

For long work, check at the start, at milestones, before new long steps and about every 15 minutes during sustained work. Don't check every operation or poll frequently. `checked_at` is in Unix seconds and display text uses local time. Use the returned `resets_at` for reset timing.

## Save a usable checkpoint

Prepare `input.json` in a private project work directory. Include all fields and replace the workspace with the actual absolute path.

```json
{
  "task_id": "my-current-task",
  "workspace": "/absolute/path/to/project",
  "objective": "Deliver a guide readable on a phone",
  "status": "in_progress",
  "completed": ["First-page content and layout"],
  "changed_files": ["docs/guide.md"],
  "verification": ["Checked desktop screenshots; mobile not checked"],
  "remaining": ["Check and fix mobile layout"],
  "blockers": [],
  "next_action": "Run the existing screenshot command in the workspace and inspect the mobile viewport"
}
```

```sh
python scripts/codex_quota_workflow.py save --file work/my-task/checkpoint.json --input work/my-task/input.json
python scripts/codex_quota_workflow.py resume --file work/my-task/checkpoint.json --task-id my-current-task --workspace /absolute/path/to/project
```

On Windows the workspace can be `C:/Projects/my-project`. Keep a separate checkpoint per task. Saving validates identity, takes an exclusive write lock, writes a temporary file and atomically replaces the checkpoint. Set `complete` only when nothing remains and there are no blockers. Confirm no writer is active before removing a stale lock; don't automatically remove another worker's lock.

`resume` shows the record and does not execute `next_action`. Before resuming, check live usage, latest instructions, current files and git state, and make sure another instance isn't already doing the work. History doesn't grant new permissions.

## Three levels of recovery

| Level | Provided here? | Verification |
| --- | --- | --- |
| Early closeout agreement | Yes | Agent actually checks usage, saves results and reports |
| Readable handoff tools | Yes | `save` succeeds and a subsequent read confirms identity and next step |
| Scheduled wake and continuation | Not built in | A real authorized host trigger and task identity have been verified |

If the user explicitly wants automatic continuation across windows, use host automation and read back the actual trigger. Verify live reset times, specified start/stop times, project, resume instructions, concurrency controls and machine/app prerequisites. If possible, try a real non-destructive wake. An untested schedule is “configured, trigger not verified.” Without a tool, say “automatic recovery is not enabled.”

Report trigger creation, actual wake, actual work output, and acceptance separately. If the user changes the start time, stop the old trigger first, then update settings, checkpoint and resume instructions. Verify the old time won't start work. Don't substitute a fixed five-hour sleep for a live reset, use repeated model polling as a scheduler, or consume quota reset vouchers.

## Implementation and limits

The two scripts were adapted from the author's existing local read-only tools, not copied from [QuotaGuard](https://github.com/LUMOSSES/QuotaGuard), which inspired the stage reserve and atomic checkpoints. Interfaces follow the [OpenAI App Server documentation](https://learn.chatgpt.com/docs/app-server). Versions, plans and host tools change; unsupported responses return `UNKNOWN`.
