# Why redesign the eight rules?

[简体中文](design-origin.zh-CN.md)

A new assistant can ask so many questions that you end up deciding everything yourself. After you've worked together for a while, a different problem emerges: you've already approved a good example, but you still have to say, “Go look at the old one.”

## From conversation to collaboration

Give the agent a useful starting point, not a copy of the author's preferences. The first draft should make deliberate choices about what comes first, where the result belongs, and which details deserve space. Once a user has chosen, edited, or explained what works, the work they actually adopted is better evidence than a questionnaire. A one-off request is not a blanket rule. Where examples conflict in the same situation, use the latest accepted approach and retain what still applies.

## When to decide and when to ask

Asking the user to settle a routine point hands the work back. Working all night in the wrong direction can be worse. Read the materials first. Consider what can be undone, what would change the whole result, and what only the user can decide. Then ask a question whose answer will actually change the work.

A project agent works with shared instructions, approved implementations, and reproducible outputs. A personal assistant also has to judge when someone is available, where a message belongs, and when to wait. The principles can be shared without forcing both into the same operating checklist. The redesign began with recurring corrections in the author's own assistant and removed personal paths and filenames from the public version. Installation shows that the rules have a home; real work is needed to see whether they improve a draft.

## Where the Codex version came from

The [detailed Chinese account](design-origin.zh-CN.md#codex-版的来历) preserves the October 21, 2026 source quotations and distinguishes them from later interpretation. The rules came from real project discussions, with further changes for tone and individual preferences on October 30. The author wanted Codex to retain its ability to do substantial work while requiring fewer prompts and less defensive language. An early “about 80% less” formulation described a desired reduction in defensiveness, not a measured outcome.

The original coding rules didn't cover the author's whole workload: research, course materials, pages, video, and desktop work also needed judgment and verification. Two points from the original discussion shaped the design: user goals and hard constraints are binding, but a suggested method can be improved within authorization; and a long task must not spend its entire allowance before giving the user a readable closeout.

That led to eight distinct responsibilities: purpose, evidence, reuse, judgment, acceptance, handoff, cost, and communication. Evidence supports a claim; acceptance checks the actual result against its intended use. Handoff preserves where work stopped; cost asks whether another step is worth taking. At the time, `resume` showed history but did not arrange automatic waking. A requested capability is not evidence that the host supports it.

The public Codex package separates durable `AGENTS.md` rules, `SKILL.md` and on-demand references, and the quota/handoff tools. The installer adds backup and managed-block updates. Users can adjust reporting, thresholds, and project rules.
