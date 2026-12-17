# New Eight Honors

<picture>
  <source media="(max-width: 600px)" srcset="assets/manifesto-en-mobile.png" />
  <img src="assets/manifesto-en.png" alt="A first draft you'd actually use." width="1120" />
</picture>

**You should be able to hand off the work without teaching your AI how to do it all over again.**

When you ask for a report, your assistant should find the last one you actually approved. It should notice why that version worked and use that judgment on the new report. A new assistant with nothing to go on should still give you a decent first draft. When you make a correction that belongs in future work, it should show up in the next draft rather than in another round of instructions.

Keep the assistant you already use. Add a set of working habits to Dot or Codex.

## Paste this into your agent

```text
Install and enable New Eight Honors from https://github.com/Cyh29hao/new-eight-honors-skill . Read INSTALL.md and follow the instructions for the assistant I’m using.
```

Your assistant tells you where the instructions can live. It asks one thing about reports: no eight-principle appendix, a folded appendix where supported, or a detailed one at the end. You can change your answer later. In a personal assistant such as Dot, the rules belong with your own working preferences. In Codex, you can start with one project and keep its existing instructions. If your assistant can't save the rules, it should say so and give you something you can paste yourself. Once installed, give it the next task as usual; you shouldn't have to add “like last time.”

## How it learns what works for you

- **Use what the person actually accepted.** Find the closest finished work and learn why it worked. Don't copy the old facts or assume the old permission still applies.
- **Start even when there is nothing to learn from yet.** Use plain language and write in the reader's order of use. Make routine decisions. On open-ended work, learn enough to recommend a direction before asking about a choice that would change the outcome.
- **Carry corrections forward.** Keep the most recent approved practice when two rules conflict in the same context. Preserve what still fits. A request for this one job stays with this one job.

## When the draft isn't right

“Lead with the answer this time. Don't change my default.”

“For future updates to my team, put the decisions we need to make in the first paragraph.”

Tell it in your own words. If the change is meant to last, it should tell you where it was saved and which tasks it applies to. [Change or remove a preference](docs/preference-lifecycle.md#english).

## The eight principles

1. Aim for the result the person needs.
2. Check what matters before making claims.
3. Look for good work to build on.
4. Make the decisions that are yours to make.
5. Review the result as the person who has to use it.
6. Leave enough behind for work to continue.
7. Spend effort where it changes the outcome.
8. Say what has moved forward and what still needs attention.

[中文](README.md) · [Installation](INSTALL.md) · [Instructions for agents](SKILL.md) · [Original Codex notes](CODEX_HISTORY_EN.md)

If it saves you from explaining something twice, give it a Star. If it doesn't, [tell us where it got stuck](https://github.com/Cyh29hao/new-eight-honors-skill/issues): the assistant you used, what you expected, and what you received. Keep private drafts out of the issue.

By [Cyh29hao](https://github.com/Cyh29hao) · [MIT](LICENSE)
