import json
from fastapi import FastAPI
from pydantic import BaseModel

from extractor import extract_meeting_info
from database import get_tasks_by_owner

app = FastAPI(title="Meeting Intelligence API")


class MeetingRequest(BaseModel):
    transcript: str


@app.get("/")
def home():
    return {"message": "Meeting Intelligence API is running!"}


@app.post("/analyze")
def analyze(meeting: MeetingRequest):

    result = extract_meeting_info(meeting.transcript)

    result = result.replace("```json", "").replace("```", "").strip()
    data = json.loads(result)

    return data


@app.get("/tasks/{owner}")
def tasks(owner: str):
    return get_tasks_by_owner(owner)

@app.post("/summary")
def summarize(meeting: MeetingRequest):

    result = extract_meeting_info(meeting.transcript)

    result = result.replace("```json", "").replace("```", "").strip()
    data = json.loads(result)

    # Build AI summary structure
    summary = {
        "summary": f"Meeting discussed {len(data.get('tasks', []))} key tasks and planning activities.",
        "key_points": [],
        "risks": [],
        "action_items": []
    }

    for task in data.get("tasks", []):
        summary["action_items"].append(task.get("task"))

        if task.get("risk"):
            summary["risks"].append(task.get("risk"))

    summary["key_points"] = [
        f"{t.get('task')} scheduled for {t.get('deadline')}"
        for t in data.get("tasks", [])
    ]

    return summary

