from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Literal

import pandas as pd
from openai import OpenAI
from pydantic import BaseModel, Field

from prompts import SYSTEM_PROMPT, build_user_prompt


class TaskRecommendation(BaseModel):
    id: int = Field(description="Task ID from the input backlog")
    title: str = Field(description="Task title copied from the backlog")
    priority: Literal["High", "Medium", "Low"] = Field(description="Recommended priority")
    suggested_owner_role: str = Field(description="Most suitable role to own the task")
    suggested_deadline_days: int = Field(description="Suggested deadline estimate in working days")
    rationale: str = Field(description="Short managerial rationale")
    blockers: list[str] = Field(default_factory=list, description="Task blockers or dependencies")
    key_risks: list[str] = Field(default_factory=list, description="Main delivery risks for this task")


class SprintPlan(BaseModel):
    summary: str = Field(description="Concise sprint-level summary")
    top_priorities: list[str] = Field(description="Most important items to tackle first")
    major_blockers: list[str] = Field(description="Most important blockers across the backlog")
    major_risks: list[str] = Field(description="Most important risks across the backlog")


class BacklogAnalysis(BaseModel):
    project_name: str = Field(description="Project name or simple label")
    recommended_sprint_goal: str = Field(description="A short sprint goal")
    tasks: list[TaskRecommendation] = Field(description="Per-task recommendations")
    sprint_plan: SprintPlan = Field(description="Overall sprint-level plan")


class BacklogAgent:
    def __init__(self, model: str = "gpt-5.4-mini") -> None:
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError(
                "OPENAI_API_KEY is not set. Create a .env file or set the environment variable first."
            )
        self.client = OpenAI(api_key=api_key)
        self.model = model

    def analyze_backlog_text(self, backlog_csv_text: str, project_name: str = "Backlog MVP") -> BacklogAnalysis:
        prompt = build_user_prompt(backlog_csv_text)

        response = self.client.responses.parse(
            model=self.model,
            input=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {
                    "role": "user",
                    "content": (
                        f"Project name: {project_name}\n\n"
                        f"{prompt}\n\n"
                        "Return one coherent sprint recommendation for the full backlog."
                    ),
                },
            ],
            text_format=BacklogAnalysis,
        )

        if response.output_parsed is None:
            raise ValueError("The model did not return parsed structured output.")

        return response.output_parsed

    def analyze_backlog_file(self, csv_path: str | Path, project_name: str = "Backlog MVP") -> BacklogAnalysis:
        csv_path = Path(csv_path)
        backlog_csv_text = csv_path.read_text(encoding="utf-8")
        return self.analyze_backlog_text(backlog_csv_text=backlog_csv_text, project_name=project_name)


def analysis_to_dataframe(analysis: BacklogAnalysis) -> pd.DataFrame:
    rows = []
    for task in analysis.tasks:
        rows.append(
            {
                "id": task.id,
                "title": task.title,
                "priority": task.priority,
                "suggested_owner_role": task.suggested_owner_role,
                "suggested_deadline_days": task.suggested_deadline_days,
                "rationale": task.rationale,
                "blockers": "; ".join(task.blockers),
                "key_risks": "; ".join(task.key_risks),
            }
        )

    df = pd.DataFrame(rows)
    if not df.empty:
        priority_order = pd.Categorical(df["priority"], categories=["High", "Medium", "Low"], ordered=True)
        df = df.assign(priority_sort=priority_order).sort_values(["priority_sort", "id"]).drop(columns=["priority_sort"])
        df = df.reset_index(drop=True)
    return df


def save_outputs(analysis: BacklogAnalysis, output_dir: str | Path = "results") -> tuple[Path, Path]:
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    json_path = output_dir / "backlog_analysis.json"
    csv_path = output_dir / "backlog_analysis.csv"

    json_path.write_text(analysis.model_dump_json(indent=2), encoding="utf-8")
    analysis_to_dataframe(analysis).to_csv(csv_path, index=False, encoding="utf-8")

    return json_path, csv_path


if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent
    backlog_path = base_dir / "backlog_sample.csv"

    agent = BacklogAgent()
    analysis = agent.analyze_backlog_file(backlog_path, project_name="Software Project Management Thesis Demo")
    json_path, csv_path = save_outputs(analysis, base_dir / "results")

    print("Sprint goal:")
    print(analysis.recommended_sprint_goal)
    print()
    print("Sprint summary:")
    print(analysis.sprint_plan.summary)
    print()
    print(f"Saved JSON to: {json_path}")
    print(f"Saved CSV to: {csv_path}")
