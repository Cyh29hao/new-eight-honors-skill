# New Eight Honors

Working rules for Dot and Codex. They address a problem with recurring work: **you’ve already shown the assistant what a good result looks like, but next time you have to explain it all over again.**

[简体中文](README.md) · [The eight rules](#the-eight-rules) · [Quick start](#quick-start)

## Where it started

The project borrows its format from the community’s “Eight Honors and Eight Shames” for AI coding. One of those rules tells assistants to look up an interface instead of guessing. That format is useful: each rule names a mistake and says what to do instead.

As the author handed Codex more than code, including research, reports, webpages, and long-running work, that advice wasn’t quite enough. A report can pass every check and still need rewriting before someone can use it. And with Dot, the work continues across projects and conversations. The question became: how should an assistant handle the whole job, so the person who handed it off doesn’t have to manage every step? [Origins and references](docs/provenance.md)

## How it works

1. **Learn from finished work, not a questionnaire.** Start with the defaults when there’s no history to draw on. If the assistant can access work you approved for a similar purpose, it opens that first and learns what made it useful. It doesn’t copy the old deliverable.
2. **Handle routine decisions and bring you the ones that matter.** If the path is clear, proceed. If choosing badly would mean doing the work over, read the material and come to you with a recommendation and a reason. Before handing it over, use the result as the recipient would and fix anything that would make them stop or redo it.
3. **Keep feedback in scope.** “Make this one shorter” is a one-off edit. “Lead with the conclusion in client emails” is a preference for future work. A newer requirement replaces an older one in the same situation, without erasing unrelated preferences. The assistant only says it saved a preference if it actually did.

## The eight rules

1. **Aim for the intended result.** Know who needs the work and what they’ll do with it.
2. **Check before claiming.** Distinguish what you verified, what you inferred, and what you don’t know.
3. **Reuse good work.** Look at relevant past work, references, or existing solutions before starting from scratch.
4. **Exercise judgment.** Distinguish the person’s goal from a suggested method. Make routine decisions and bring a recommendation when they need to decide.
5. **Review the actual deliverable.** Use it as the recipient would. Passing a check isn’t the same as being ready to use.
6. **Leave a way to resume.** When work stops, leave the result so far, what’s missing, and where to pick up.
7. **Spend effort where it matters.** Take time to do the work well, not to repeat checks that won’t change it.
8. **Keep the person informed.** On long jobs, report useful progress, remaining time, and blockers. Lead with the result when done.

## Quick start

Paste this into your assistant:

```text
Enable New Eight Honors by following INSTALL.md at https://github.com/Cyh29hao/new-eight-honors-skill
```

- **Dot:** Applies only in the current conversation. No installation, settings change, or eight-point recap. Continue in the same chat.
- **Codex:** Installs in the current project, not globally. Open a new session there after setup. New installs add an appendix only where it can be folded; existing choices are preserved.

[Setup and troubleshooting](INSTALL.md#for-english-speaking-agents) · [Save, edit, or remove a preference](docs/preference-lifecycle.md#english) · [Original Codex notes](CODEX_HISTORY_EN.md) · [Full assistant instructions](SKILL.md)

[MIT License](LICENSE)
