<div align="center">

# New Eight Honors

Eight rules for Dot and Codex: start from work you've approved and handle the ordinary steps through handoff.

**[One-line setup](#one-line-setup)** · [The eight](#the-eight) &nbsp;|&nbsp; [简体中文](README.md)

</div>

You handed off the work, but you're still finding the old draft, chasing updates, and checking the result. We borrowed the format of the community's [Eight Honors and Eight Shames for AI programming](https://github.com/langbot-app/LangBot/blob/8f2b177145eae8649f22d0a9cc0242a04a4a498f/AGENTS.md) and adapted our Codex project rules for Dot: start from a relevant example when there is one, and get on with the task when there isn't.

## One-line setup

Send this to Dot or in the Codex project where you want the rules:

```text
Follow INSTALL.md at https://github.com/Cyh29hao/new-eight-honors-skill to enable New Eight Honors. Use it only in this Dot conversation or this Codex project. Do not add permissions or change global settings.
```

- **Dot:** Try it in this conversation without changing standing settings. Stay here and give it a task.
- **Codex:** With access to the source and permission to write to the project, it adds skill files and its own block without replacing the other project rules. Once it confirms the files are written, open a new session in the same project to load the rules and give it an ordinary task.

Using regular chat, or can't the assistant open the repository? Open the [short rules](references/personal-agent.md#english-fallback) and paste the text into the conversation. [Setup, preferences, and removal](INSTALL.md#for-english-speaking-agents)

## What the assistant does

**Start with the accepted version.** Open an example the person approved, if it's relevant and available within existing permissions. If there isn't one, start with this task's reader and purpose. Keep what was already agreed when revising something. If the direction is wrong, reread the original request and look at the deliverable instead of patching just the last comment.

**Own routine steps; think before asking about a big choice.** Research, make routine calls, and keep going without waiting for “continue.” Bring a recommendation for decisions that could remake the result. Prepare the step before asking for sign-in or permission.

**Try the step the recipient will actually take.** Use the file or entry point they'll receive. A file that opens isn't necessarily clear; passing tests isn't proof of submission.

A one-time correction stays local. Carry a preference forward only when the person wants that and the assistant can save it. Replace conflicts without dropping what still works. [How preferences carry over](docs/preference-lifecycle.md#english)

## The eight

[Origins and sources](docs/provenance.md)

1. **Get the goal right.** Find out who will use the result and for what. Don't ask if it's already clear.
2. **Check the facts.** Say what you found and label estimates.
3. **Reuse good work.** Open a relevant reference before deciding what to borrow.
4. **Make an informed decision.** Own routine choices and ask about those that change the direction.
5. **Verify the real deliverable.** Try it the way the recipient will use it.
6. **Leave a usable handoff.** Record where to resume; a note doesn't restart work.
7. **Stop repeating what doesn't help.** Try a different route or explain what is blocked.
8. **Give useful updates.** On longer tasks, say what moved, what's left, and what got in the way.

These are rules for the assistant, not a scorecard for you. Progress updates are separate. Dot trials default to no appendix. Fresh Codex installs default to a folded appendix only where the interface supports folding.

[Full rules](SKILL.md) · [Manual setup](docs/installation.md) · [Which assistants can use it](docs/compatibility.md) · [What's been checked](docs/validation.md) · [MIT](LICENSE)
