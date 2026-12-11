# Free Prompt Catalog

A directory of 100+ reusable AI prompt templates for common tasks (writing, analysis, coding, organization) with descriptions, use-case tags, expected output format, and model notes.

## Usage

Quick start commands:

```bash
# List all available templates
ls

# Read a specific template
cat writing/prompt_01.md

# Search for templates by tag
grep -l "tags: business" writing/
```

```bash
# Read all writing templates
for f in writing/*.md; do echo "=== $f ==="; head -5 "$f"; done
```

```bash
# Validate the catalog structure
python3 -m pytest tests/
```

## Purpose

For users who cope by reinventing prompts or paying for prompt libraries. This catalog is free, beginner-friendly, and local-first — no API key required for most templates. Maintained by Asdale Dynamics, LLC.

## Quick Start

Browse templates by category or use case:

```bash
# List all available templates
ls

# Read a specific template
cat writing/prompt_01.md

# Search for templates by tag
grep -l "tags: business" writing/
```

## Directory Structure

```
writing/       → Business communication, emails, documents
analysis/      → Data analysis, code review, insights
coding/        → Python functions, SQL queries, generators
organization/  → Meeting agendas, planning, retrospectives
```

## How to Use a Template

1. Choose a template matching your task category
2. Fill in the `[placeholder]` values with your specific details
3. Paste into your preferred AI (Claude, ChatGPT, local LLM)
4. Adjust based on output quality

**Example:**

```bash
# Generate a professional email
cat writing/prompt_01.md
# Then use: "Act as a professional writer. Draft a friendly email to a recruiter regarding a job application. Key points: my background in nursing, interest in AI healthcare tools. Keep under 200 words."
```

## Template Categories

- **Writing** — emails, resumes, summaries, documentation (41 templates)
- **Analysis** — data reports, code review, insights (22 templates)
- **Coding** — Python functions, SQL queries, generators (22 templates)
- **Organization** — meeting agendas, planning, retrospectives (22 templates)

**Total: 107 templates and counting**

## Contributing

Add your own templates by creating a new `.md` file in the appropriate category folder, following the same format as existing templates.

## License

MIT LICENSE — see LICENSE file for details.

Copyright (c) 2026 Asdale Dynamics, LLC