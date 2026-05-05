# Agentic AI Backlog Planner

A lightweight MBA thesis prototype that uses Generative AI to support software project management planning. The application reads a software project backlog from a CSV file and produces structured recommendations for task prioritization, role assignment, deadline estimation, sprint planning, blockers, and delivery risks.

The project is designed as a practical demonstration of how an AI-based planning assistant can help a Project Manager or Engineering Manager make faster and more structured backlog-planning decisions.

---

## 1. Project Purpose

Software project managers often need to review backlogs that contain many tasks with different levels of business value, urgency, complexity, and dependency relationships. In real agile environments, this process can become time-consuming and inconsistent, especially when several teams or roles are involved.

This prototype demonstrates how a prompt-driven AI planning assistant can:

- Interpret backlog items written in natural language.
- Recommend task priority levels.
- Suggest suitable owner roles.
- Estimate simple delivery deadlines in working days.
- Identify blockers, dependencies, and implementation risks.
- Produce a sprint goal and sprint-level planning summary.
- Export the results as CSV and JSON for further review.

The system is not intended to replace a Project Manager. Instead, it acts as a decision-support tool that provides a first structured planning draft which can then be reviewed, corrected, and approved by a human manager.

---

## 2. What the Application Does

The application accepts a backlog CSV as input. If no file is uploaded, it uses the included `backlog_sample.csv` file.

Each backlog item is analyzed by an OpenAI model using a project-management prompt and a strict structured output schema. The response is then converted into a table and displayed in a Streamlit web interface.

For every task, the system returns:

- Task ID
- Task title
- Recommended priority: `High`, `Medium`, or `Low`
- Suggested owner role
- Suggested deadline in working days
- Managerial rationale
- Blockers or dependencies
- Key risks

At sprint level, the system returns:

- Recommended sprint goal
- Sprint summary
- Top priorities
- Major blockers
- Major risks

The generated output is saved automatically in the `results/` folder as:

- `backlog_analysis.json`
- `backlog_analysis.csv`

---

## 3. Current Implementation Status

This repository contains a working Minimum Viable Product.

The current implementation is best described as a **prompt-driven AI planning assistant with structured outputs**. Although the application uses the title “Agentic AI Backlog Planner”, the current version does not yet implement a full autonomous agent loop. It does not independently call external tools, update GitHub issues, modify project boards, remember previous decisions, or execute multi-step plans.

Instead, it performs a single structured analysis of a backlog and returns recommendations.

This makes the system simple, easy to run, easy to explain, and appropriate for an MBA implementation project. A more advanced version could extend the prototype into a more agentic system by adding tool use, memory, validation loops, and integrations with project-management platforms.

---

## 4. Repository Structure

```text
mbathesis/
│
├── app.py                  # Streamlit web interface
├── agent.py                # Main AI analysis logic and structured output models
├── prompts.py              # System prompt and user prompt builder
├── backlog_sample.csv      # Example backlog used when no CSV is uploaded
├── requirements.txt        # Python dependencies
├── README_windows.md       # Windows-specific setup guide
├── .env.example            # Example environment variable file
├── ak_notes.yaml           # Quick local setup notes
│
└── results/
    ├── backlog_analysis.json   # Example structured JSON output
    └── backlog_analysis.csv    # Example tabular CSV output
