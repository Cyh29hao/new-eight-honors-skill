# New Eight Honors

Working rules for Dot and Codex. When the assistant takes on a familiar task, it checks work you’ve already approved. When it needs you to make a decision, it reads the relevant material first and comes with a recommendation.

[简体中文](README.md) · [Setup guide](INSTALL.md#for-english-speaking-agents) · [Working rules](SKILL.md)

## Quick start

Paste this into your assistant:

```text
Enable New Eight Honors by following INSTALL.md at https://github.com/Cyh29hao/new-eight-honors-skill
```

- **Dot:** Applies only in the current conversation. Nothing is installed, and standing settings don’t change. Continue in the same chat.
- **Codex:** Installs in the current project, without changing global settings. After setup, start a new session in that project.

## How it works

- **Look at approved work first.** If the assistant can access a relevant past deliverable you approved, it opens it before starting. Otherwise, it works from the current request without making you fill out a preference form.
- **Handle routine decisions.** If choosing the wrong direction would mean substantial rework, the assistant reads the material, recommends an option, and asks you to decide.
- **Separate one-off edits from standing preferences.** Feedback for the current draft stays there. Feedback for future work of the same kind is saved only where the assistant can store and retrieve it.
- **Review the result before handing it over.** The assistant opens it as the reader would and fixes anything that’s hard to follow, hard to find, or likely to need rework.

## Documentation

- [Setup and troubleshooting](INSTALL.md#for-english-speaking-agents)
- [Save, change, or remove a preference](docs/preference-lifecycle.md#english)
- [Original Codex notes](CODEX_HISTORY_EN.md)

[MIT License](LICENSE)
