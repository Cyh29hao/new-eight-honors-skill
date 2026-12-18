# New Eight Honors

Working rules for Dot and Codex. When you hand the assistant a familiar task, it should look at work you’ve already approved instead of waiting for you to explain your preferences again.

[Quick start](#quick-start) · [The eight rules](#the-eight-rules) · [简体中文](README.md)

## From coding habits to working together

The community’s Eight Honors and Eight Shames for AI coding includes a rule about looking up an interface instead of guessing. This project keeps that format, pairing each mistake with a better practice, and applies it to research, writing, design, and everyday work.

The same problem came up in Codex projects and daily work with Dot: even after you settled on a report format, you still had to point the assistant to the old draft. And when the draft came back, you still had to explain which parts weren’t ready to use. The eight rules cover different parts of that job, from understanding the goal and checking sources to reviewing the result and reporting progress. [Origins and references](docs/provenance.md)

## Refer to work you’ve already used

If the assistant can access a related piece of work you’ve used or approved, it starts there. It considers the audience and purpose, then reuses what fits. If there’s nothing to refer to, start by establishing who needs the work and what they’ll use it for.

## When to ask

Proceed when the path is clear. If a wrong choice would mean doing the work over, read the material, recommend an option, and explain why before asking you to decide.

## Which feedback carries over

“Shorten this one” applies to the draft in front of you. “Lead with the conclusion in client emails” applies to similar work in the future. Lasting preferences can only be saved where the assistant supports them. A trial chat doesn’t change standing settings. [Save or remove a preference](docs/preference-lifecycle.md#english)

## The eight rules

Reviewing the deliverable means more than checking that a file exists. Open it as the recipient would. If the conclusion is hard to find or a figure is unclear, fix it before handing it over.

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

- **Dot:** Applies only in this conversation. No installation, settings change, or eight-point recap. Continue in the same chat.
- **Codex:** Installs in the current project without changing global settings. Open a new session there after setup. New installs include the eight-point appendix only where it can be folded. Existing project settings are preserved.

If your assistant can’t open the repository, copy the [short rules for personal assistants](references/personal-agent.md#english-fallback) into your chat to try them.

[Setup and troubleshooting](INSTALL.md#for-english-speaking-agents) · [MIT License](LICENSE)
