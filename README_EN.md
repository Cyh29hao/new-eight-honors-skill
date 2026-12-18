# New Eight Honors

Eight working rules for Dot and Codex. They don't give the assistant new tools or permissions.

You handed off the work, but you're still finding the old draft, chasing updates, and checking the result. Next time around, you have to explain the same choices again. These rules put that work back with the assistant: find a reference, make routine decisions, and check the actual deliverable. Start from what the person has approved; work can still start without a precedent.

[One-line setup](#one-line-setup) · [The eight](#the-eight) · [中文](README.md)

## One-line setup

- **Dot:** Send the line in your Dot conversation. Try it there without changing standing settings.
- **Codex:** Send it in the project where you want the rules. Setup adds a block to the project's `AGENTS.md` and installs the skill files in that project. It backs up existing rules, leaves global settings alone, and has the assistant check for conflicts before installation.

```text
Enable New Eight Honors by following INSTALL.md at https://github.com/Cyh29hao/new-eight-honors-skill.
```

Stay in the same Dot conversation. For Codex, once the assistant confirms which project was updated, open a new session there and give it a normal task.

Using regular chat, or can you open the repository but your assistant can't? Paste the [short rules](references/personal-agent.md#english-fallback). [Setup, preferences, and removal](INSTALL.md#for-english-speaking-agents)

## What the assistant should do

**Start with the approved version.** Find relevant work within existing permissions. Decide what can carry over and what must stay intact. If there is no useful reference, start with this task's reader and purpose.

**Keep going on ordinary steps.** Research, make routine choices, and check the work without waiting for “continue.” If a choice could change the whole result, look into it and bring a recommendation. If the person needs to sign in or give permission, prepare that step first.

**Check what the recipient will actually get.** Open the file, follow the link, or try the step that matters. A passing test is not a readable deliverable or proof of submission.

A one-off correction stays local. If the person wants a preference to carry over, keep it scoped to that kind of work. Replace conflicting habits without dropping what still works. [How preferences carry over](docs/preference-lifecycle.md#english)

## The eight

The format borrows from the community's [Eight Honors and Eight Shames for AI programming](https://github.com/langbot-app/LangBot/blob/8f2b177145eae8649f22d0a9cc0242a04a4a498f/AGENTS.md). This version started as project rules for Codex and later expanded to Dot: the work is not always code, and someone may need to use it or take it over. [Origins and sources](docs/provenance.md)

1. **Get the goal right.** Find out who will use the result and for what. Don't ask if it's already clear.
2. **Check the facts.** Say what you found and label estimates.
3. **Reuse good work.** Open a relevant reference before deciding what to borrow.
4. **Make an informed decision.** Own routine choices and ask about those that change the direction.
5. **Verify the real deliverable.** Try it the way the recipient will use it.
6. **Leave a usable handoff.** Record where to resume; a note doesn't restart work.
7. **Stop repeating what doesn't help.** Try a different route or explain what is blocked.
8. **Give useful updates.** On longer tasks, say what moved, what's left, and what got in the way.

These are rules for the assistant, not a scorecard for you. Progress updates are separate. Dot omits the appendix by default in a trial; a fresh Codex install folds it at the end where the interface supports folding.

[Full rules](SKILL.md) · [Manual setup](docs/installation.md) · [Which assistants can use it](docs/compatibility.md) · [What's been checked](docs/validation.md) · [MIT](LICENSE)
