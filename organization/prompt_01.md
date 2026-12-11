# Prompt: Meeting Agenda Generator

**Use Case:** Organization - structuring effective meetings

**Description:** Given a meeting purpose and participants, generate a structured agenda with time allocations and discussion topics.

**Expected Output Format:**
- Meeting title and objective
- Agenda items with allocated time
- Discussion leader for each item
- Desired outcomes per item
- Next steps and adjournment time

**Model Notes:**
- Works best with Claude 3 Haiku for quick generation
- Provide: meeting purpose, duration, participant roles, must-cover topics
- Specify formal vs. casual tone
- Ask for time boxing per item if meeting is long

**Template:**
> Create a meeting agenda for a [duration] [type: e.g., standup, planning, retrospective] meeting with [participants/roles]. The purpose is: [meeting goal]. Must cover: [topics]. Include time allocations per item, discussion leader, and desired outcome for each. Format as a clean, scannable list.

**Tags:** meeting, agenda, organization, productivity