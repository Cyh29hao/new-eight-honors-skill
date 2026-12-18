# Sources, influences, and what changed

[简体中文](provenance.zh-CN.md)

## The concept predates this project

The common AI coding Eight Honors and Eight Shames covers looking up interfaces, confirming requirements, checking business facts, reuse, testing, architecture, honesty, and careful refactoring. Documented appearances include a [September 12, 2025 LINUX DO reply](https://linux.do/t/topic/952503/27), [LangBot's November 6, 2025 AGENTS.md](https://github.com/langbot-app/LangBot/blob/8f2b177145eae8649f22d0a9cc0242a04a4a498f/AGENTS.md), and a [July 22, 2026 independent blog account](https://www.cxl--package.top/posts/programmer-eight-honors-shames/). These establish circulation and project adoption, not original authorship or overall reach. An earlier thread, topic/917534, was not verified to contain the eight rules and is not used as a dating source.

[wangcangxing/ai-eight-honors-eight-shames](https://github.com/wangcangxing/ai-eight-honors-eight-shames) already packaged the concept as a skill with AGENTS.md integration and reporting. This repository claims no first for the concept, skill packaging, or agent reporting. Rights to other projects, names, and text remain with their respective owners.

## This version's contribution

The author's local rules developed over time, with an October 21, 2026 revision marker and a public release on October 29. This version combines goal/method separation, judgment within authorization, verification of actual outputs, specific reporting after the normal result, an allowance reserved for closeout, and separate checks for checkpoints, scheduling, and recovery. Small tasks stay small. This is a combination of practices for research, creative, engineering, and desktop work, not a claim that no one else uses them.

The public package does not copy the author's full local AGENTS.md or include account data, private paths, course materials, or third-party project materials. The author's global rules remain separate.

## What was borrowed, and what wasn't

| Reference | Used here | Not carried over |
| --- | --- | --- |
| [水仙.skill](https://github.com/Cyh29hao/shuixian-skill) | One-line positioning, first-screen presentation, natural-language entry, deeper docs and separate examples | Persona and community listings are not endorsements |
| [Distilly (formerly colleague-skill)](https://github.com/titanwings/distilly/blob/dot-skill/README.md) | Familiar situations before mechanisms | Its relationship narrative and long update wall |
| [PUA README](https://github.com/tanweai/pua/blob/main/README.zh-CN.md) | Start with observable failures | Role tactics and performance numbers |
| [obra/superpowers](https://github.com/obra/superpowers) | Explain visible work, modular entry points, installation and verification | Mandatory approval, TDD, or agent chains |
| [anthropics/skills](https://github.com/anthropics/skills) | SKILL.md and on-demand references | Format compatibility is not host validation or endorsement |
| [Codex Skills](https://learn.chatgpt.com/docs/build-skills) and [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) | Separate skills and durable rules; project and user scopes | No change to host loading or guarantee of a per-turn match |
| [Codex App Server](https://learn.chatgpt.com/docs/app-server) | Read-only quota and actual window metadata | No reset-credit use or universal window assumption |
| [QuotaGuard](https://github.com/LUMOSSES/QuotaGuard) | Reserve for phases and write handoffs atomically; reuse the author's own tools | No upstream source or dependencies; reading a handoff is not scheduling |
| OpenAI's local skill-installer | Reviewed ZIP download, path validation and existing-directory protection | No upstream source copied; project backup, merge, repeat updates and recovery implemented separately |
| [Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents) | Start simple, use feedback and define stopping conditions | No endorsement of this skill's success rate |

The rule responsibilities, reporting and setup guidance, packaging, and visuals were made for this version. The quota tools were adapted from the author's previous implementation without new Python dependencies. The October 29 Codex record uses excerpts from one real project; the images re-typeset those excerpts rather than showing native screenshots. Private source logs were not published. See the [design history](design-origin.md) and [validation record](validation.md) for context and evidence limits. Single runs cannot establish success rates, quota savings, compatibility across models, or uninterrupted operation.
