"""
Shared taxonomy for the Chhattisgarh Civic Problem Tracker.
Buckets are chosen to match: administration-level problems, citizen-centric
service gaps, corruption, and municipal issues -- the recurring, systemic
stories (not one-off crime/human-interest/political items).
"""

CATEGORIES = [
    "Education & Schools",
    "Healthcare & Public Health",
    "Water Supply & Sanitation",
    "Municipal Governance & Urban Infrastructure",
    "Corruption & Financial Fraud",
    "Administrative Accountability",
    "Public Protest & Citizen Grievance",
    "Agriculture & Farmer Welfare",
    "Wildlife & Forest Governance",
    "Public Safety & Infrastructure Hazards",
]

NON_PROBLEM_CATEGORIES = [
    "Crime & Law and Order",       # one-off criminal incidents, not systemic governance failure
    "Politics & Party News",
    "Human Interest / Achievement",
    "Weather & Seasonal Alert",
    "Cultural / Religious Event",
    "Routine Administrative News",  # transfers, announcements with no problem signal
    "Other / Roundup",
]

SEVERITIES = ["High", "Medium", "Low"]
