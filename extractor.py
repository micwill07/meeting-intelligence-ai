import time
from google import genai
import os
from dotenv import load_dotenv
from prompt import PROMPT

load_dotenv()
print(os.getenv("GEMINI_API_KEY"))

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def extract_meeting_info(transcript):
    return """
{
  "project":"Payment Integration",
  "tasks":[
    {
      "owner":"Rahul",
      "task":"Coordinate backend team",
      "deadline":"Friday"
    }
  ],
  "blockers":["Vendor API unstable"],
  "risks":["Phase 2 delay"],
  "priority":"High"
}
"""