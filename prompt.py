PROMPT = """
You are an AI Meeting Intelligence Assistant.

Extract the following meeting transcript into structured JSON.

Return ONLY valid JSON.

Schema:

{
  "project": "",
  "tasks": [
    {
      "owner": "",
      "task": "",
      "deadline": ""
    }
  ],
  "blockers": [],
  "risks": [],
  "stakeholders": [],
  "escalations": [],
  "teams": [],
  "decisions": [],
  "priority": "",
  "followups": []
}

Meeting Transcript:

"""