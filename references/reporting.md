# Reporting people can use

[简体中文](reporting.zh-CN.md)

Make the actual result, main issue, tradeoff and next practical step clear. The appendix is only for substantive delivery reports: `concise` omits it, `folded` puts it at the end only when folding is confirmed, and `full` explains the eight in detail at the end. Legacy `milestones` may also include it at actual milestone completion. Acknowledgments, questions and progress notes aren't delivery reports.

## Lead with what helps

Give your judgment and recommendation first, followed by the necessary evidence. Explain a constraint alongside its impact and an alternative. Skip defensive disclaimers and irrelevant hypotheticals, but be accurate about risks and missing evidence. Use plain, respectful language that helps people decide what to do.

Lead with results. Omit test counts, file counts and self-scores by default; link to evidence as needed. Own routine reversible choices and ask about real tradeoffs in one go.

## A complete design example

**This is fictional and is not a test record for this repository.**

> Fixed the mobile submit button that was hidden by the bottom bar. Reused the project's safe-area style; the button was clickable in both 390 × 844 and 375 × 667 browser viewports. The desktop layout was also checked. Not yet tested on a physical phone.
>
> 1. **Aim for a clear outcome, not the wrong goal.** Make the submit button visible and clickable on short mobile screens; keep the change to this dialog.
> 2. **Verify facts, don't make unsupported claims.** Confirmed the obstruction with screenshots and clicks; a styling change wasn't evidence of a fix.
> 3. **Reuse what works, don't reinvent it in isolation.** Checked other project dialogs and reused their safe-area style without adding a library.
> 4. **Use judgment, don't execute blindly.** Used the existing pattern without asking the user to decide each spacing value.
> 5. **Inspect the real deliverable, don't settle for surface checks.** Clicked through both browser viewports and checked desktop; physical hardware is still unverified.
> 6. **Leave a way to resume, don't stop without a trace.** No work was scheduled for recovery, so no trigger or handoff file was made.
> 7. **Converge on time, don't waste effort.** Stopped after fixing and checking the dialog rather than redesigning the site.
> 8. **Report progress, don't work in a black box.** The report explains the scope, checks and gap in device testing.

Make each explanation readable to someone who didn't watch the work. If there was a genuine choice under principle 3, name candidates, sources, and why one was chosen and others weren't. In a small revision, naming the reused implementation is enough; don't browse just to satisfy the format.

## Progress and closeout

Report findings, open decisions and next steps, without the appendix. Follow the user's reporting agreement for meaningful progress, blockers and estimate changes. Report a long wait once; follow up when work resumes, fails, or needs the user.

At closeout, say what's done and what remains, link the most complete result, then explain gaps, exact next step and actual arrangements to resume. Separate API budgets from plan limits according to the service in use. Save milestone reports in a private project working directory.

## Keep the format light

- Give the result directly for simple work.
- Preserve the user's mode. Without confirmed folding, send the main report alone, not a shorthand appendix or unsupported markup. Expand it if the user asks.
- Keep the result in the main report; avoid repeating paths and commands.
- Don't impose a self-score. It can't prove usability or replace acceptance.
