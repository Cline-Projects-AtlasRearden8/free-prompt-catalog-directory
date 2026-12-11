# Prompt: Python Function Generator

**Use Case:** Coding - quickly generate a Python function for a specific task

**Description:** Given a description of what a function should do, produce a complete, well-documented Python function with type hints.

**Expected Output Format:**
- Function signature with type hints
- Docstring describing purpose, arguments, and return value
- Complete function implementation
- 1-2 simple test cases with expected output

**Model Notes:**
- Works best with Claude 3.5 Sonnet or GPT-4o
- Specify Python version if relevant (3.8+ features)
- Request specific standard library only if desired
- Ask for explanation of the algorithm if needed

**Template:**
> Write a Python function that [description of what it should do]. Use type hints for all parameters and return value. Include a docstring with: parameter descriptions, return value description, and a one-sentence purpose. Provide 2 test cases with expected outputs. Keep it to standard library only. Language level: Python [3.x].

**Tags:** python, function, coding, automation