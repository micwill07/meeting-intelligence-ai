from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

transcripts = [
"""Engineering Sync Meeting

The payment integration is delayed because the Vendor API is unstable.

Rahul will coordinate with the backend team before Friday.

Priya escalated the issue to leadership.

If the issue persists, the Phase 2 release may slip by one week.

The backend and QA teams will meet again on Monday.

Priority is High.""",

"""The mobile app redesign is waiting for UX approval.

Ananya will finalize the wireframes by Wednesday.

The development team cannot begin implementation until designs are approved.

Rohit raised concerns about timeline slippage.

Marketing depends on this release for the summer campaign.""",

"""Recruitment for Data Engineers is delayed because candidate approvals are pending.

Sneha will coordinate with Finance before Thursday.

The hiring delay may affect the Analytics project launch.

HR escalated the issue to the COO.""",

"""The warehouse automation rollout is blocked due to hardware shortages.

Karan will contact the supplier today.

If the shipment is delayed, deliveries in North India will be affected.

The operations head marked this as Critical priority.""",

"""The CRM migration is complete.

The payment gateway integration is still blocked because the vendor has not shared production credentials.

Rahul will follow up tomorrow.

Megha approved the CRM deployment.

The payment issue has been escalated to senior management.

If unresolved this week, customer onboarding will be delayed."""
]

for i, t in enumerate(transcripts):
    response = client.post("/analyze", json={"transcript": t})
    print(f"\n--- Testcase {i+1} ---")
    print(response.json())