# New Eight Honors

## Stop explaining the same job from scratch

Working rules for Dot and Codex. The assistant looks for methods you’ve already approved. If there’s no past work to draw on, it starts with these rules.

[Quick start](#quick-start) · [The eight rules](#the-eight-rules) · [简体中文](README.md)

## From writing code to handling the whole job

The community’s Eight Honors and Eight Shames for AI coding has a rule about looking up an interface instead of guessing. We borrow that format: name the mistake and say what to do instead.

Once we were handing Codex reports, research, and webpages, and using Dot for everyday work, a different problem kept coming up: **the assistant could finish the task, but we still had to find the old draft, make every decision, and clean up the result.** These rules cover the work from first request to usable deliverable. [Origins and references](docs/provenance.md)

## Three things the assistant does

### 01　Read work you’ve already approved

Open a relevant past result if it’s available and reuse what fits. If it isn’t, get started without asking you to fill out a preference form.

### 02　Handle routine work; bring a recommendation for big decisions

If a choice could mean doing the work over, read the material before asking you to decide. Before delivery, open the result and use it the way the recipient would.

### 03　Keep feedback in scope

“Shorten this one” is a one-off. “Lead with the conclusion in client emails” is a preference for similar work. [Save or remove a preference](docs/preference-lifecycle.md#english)

## The eight rules

| Avoid | Do instead |
| --- | --- |
| Mistaking the request for the goal | **Find out what the result needs to do** |
| Making claims without evidence | **Check and report what you know** |
| Starting from scratch by default | **Reuse good work** |
| Following a suggestion blindly | **Exercise judgment** |
| Treating a passed check as success | **Review the actual deliverable** |
| Stopping without a handoff | **Leave a way to resume** |
| Spending effort that won’t change the result | **Know when to stop** |
| Making people ask for progress | **Keep the person informed** |

[Full assistant instructions](SKILL.md) · [Original Codex notes](CODEX_HISTORY_EN.md)

## Quick start

Paste this into your assistant:

```text
Enable New Eight Honors by following INSTALL.md at https://github.com/Cyh29hao/new-eight-honors-skill
```

- **Dot:** Applies to this conversation only. No installation, settings change, or eight-point recap.
- **Codex:** Installs in the current project. Open a new session there after setup. New installs add an appendix only when it can be folded; existing choices stay as they are.

[Setup and troubleshooting](INSTALL.md#for-english-speaking-agents) · [MIT License](LICENSE)
