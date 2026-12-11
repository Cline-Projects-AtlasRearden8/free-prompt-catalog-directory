# Prompt: Data Analysis Report

**Use Case:** Making sense of datasets without coding - quick insights and trends

**Description:** Given a description or small dataset, identify key trends, patterns, and insights. Outputs a readable report suitable for non-technical stakeholders.

**Expected Output Format:**
- Overview of the dataset/description
- Key trends identified
- Notable outliers or anomalies
- Simple visual suggestions (charts, graphs)
- 3 actionable recommendations

**Model Notes:**
- Works best with Claude 3.5 Sonnet for balanced reasoning
- Provide data in text form (CSV excerpts, description) or describe the dataset
- Specify the audience (executive, technical, general)
- Ask for "so what?" implications, not just descriptions

**Template:**
> I have [description of dataset or data]: [paste data or describe]. Analyze this data and identify: 1) Key trends patterns, 2) Any notable outliers, 3) Simple visual chart types that would illustrate the findings, 4) 3 actionable recommendations based on the insights. Keep the report under 500 words, suitable for a non-technical audience.

**Tags:** data, analysis, insights, report