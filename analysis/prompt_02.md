# Prompt: Code Review Feedback

**Use Case:** Developers - getting constructive code review comments

**Description:** Given a code snippet, generate constructive review feedback focusing on correctness, readability, performance, and best practices.

**Expected Output Format:**
- Summary of what the code does
- Strengths of the implementation
- Areas for improvement with specific line references (conceptual, not line numbers)
- Suggested refactoring approaches
- Potential bugs or edge cases

**Model Notes:**
- Works best with Claude 3.5 Sonnet for code understanding
- Provide language, framework, and context
- Specify focus areas (security, performance, style, correctness)
- Include coding standards or style guide if available

**Template:**
> Here is my [language] code: [paste code]. I'm reviewing it for [focus: correctness/readability/performance/security]. Please: 1) Summarize what the code does, 2) Highlight strengths, 3) Point out 3 improvement areas with code examples, 4) Suggest specific refactoring. Follow [language] best practices and [framework] conventions if applicable.

**Tags:** code, review, programming, feedback