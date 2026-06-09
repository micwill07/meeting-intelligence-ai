from extractor import extract_meeting_info

transcript = """
The payment integration is delayed because the Vendor API is unstable.
Rahul will coordinate with the backend team before Friday.
Priya escalated the issue to leadership.
"""

result = extract_meeting_info(transcript)

print(result)