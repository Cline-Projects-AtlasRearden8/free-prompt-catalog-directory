# Prompt: Meeting Summary Generation

**Use Case:** Productivity - capturing key points from meetings or calls

**Description:** given a meeting transcript or notes, extract decisions, action items, and follow-ups in a structured format.

**Expected Output Format:**
- Meeting title and date
- Key decisions made
- Action items (who, what, by when)
- Open questions or concerns
- Next meeting suggestion

**Model Notes:**
- Works best with Claude 3 Opus for long transcripts
- Provide raw transcript or bullet-point notes
- Specify desired length (brief vs. detailed)
- Include speaker labels if available for easier parsing

**Template:**
> Here is a meeting transcript/notes: [paste text]. Extract the following: 1) Key decisions made, 2) Action items with owner and deadline, 3) Any open questions or unresolved issues, 4) Suggested topics for next meeting. Format as a structured summary with clear sections. Keep it scannable.

**Tags:** meeting, productivity, notes, summary