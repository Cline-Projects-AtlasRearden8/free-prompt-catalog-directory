# Prompt: SQL Query Generator

**Use Case:** Database work - writing queries without memorizing SQL syntax

**Description:** Given a description of data retrieval needs, generate a SQL query for the specified database type.

**Expected Output Format:**
- Complete SQL query
- Brief explanation of what the query does
- Note on performance considerations
- Optional: indexes or optimizations

**Model Notes:**
- Works best with GPT-4o for complex JOINs and dialects
- Specify database type (PostgreSQL, MySQL, SQLite, etc.)
- Provide table schemas if the query is complex
- Ask for explanation of complex portions

**Template:**
> I have a [database type] database with tables [list relevant tables and their key columns]. Write a SQL query to [description of data needed]. Include: [specific JOINs, WHERE conditions, GROUP BY, ORDER BY]. Explain the query logic. Provide performance tips if applicable.

**Tags:** sql, database, query, coding