# Prompt: Project Retrospective

**Use Case:** Team organization - reflecting on completed projects

**Description:** given a project's outcomes (successes, failures, metrics), generate a structured retrospective with actionable improvements for future projects.

**Expected Output Format:**
- Project overview (duration, goals, outcomes)
- What went well (3-5 items)
- What didn't go well (3-5 items)
- Action items with owners and deadlines
- Key learnings for future projects

**Model Notes:**
- Works best with Claude 3 Opus for deep analysis of complex projects
- Provide: project timeline, team size, deliverables, metrics/data
- Specify retrospective format (timed, open discussion, silent brainstorming)
- Ask for emotional state check-in if team dynamics are relevant

**Template:**
> Conduct a retrospective for [project name] that ran from [start] to [end] with [team size] people. Goals were: [goals]. Actual outcomes: [results/metrics]. Please structure the retrospective into: 1) What went well (3-5 specific items), 2) What didn't go well (3-5 specific items), 3) Action items with owners and deadlines (max 5), 4) 3 key learnings for future projects. Keep it constructive and blameless.

**Tags:** retrospective, project, team, improvement