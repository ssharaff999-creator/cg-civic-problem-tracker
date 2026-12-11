"""
Zero-dependency, keyword-based fallback classifier for unattended runs
(GitHub Actions has no Claude/LLM access by default). Lower nuance than a
manual/LLM pass -- any day's classify_<date>.py can later be overwritten by
a human/Claude review for better summaries; build_database.py always prefers
an existing scripts/classify_<date>.py file over this fallback.
"""
import re

# (category, theme, severity, keywords) -- checked in order, first match wins.
# Waste/drainage split out from the generic municipal bucket on purpose: it is
# the single most repeated, cross-district pain point in this dataset (garbage
# collection + open drains), and now an active civic-election issue (Dec 2026
# Nagar Nigam/Nagar Panchayat polls) -- worth tracking as its own signal, not
# diluted into "municipal_issue_auto".
RULES = [
    ("Corruption & Financial Fraud", "financial_fraud_auto", "High",
     ["घोटाल", "ठगी", "ठगे", "ठग", "धोखाधड़ी", "गबन", "फर्जी", "स्कैम", "हिसाब नहीं",
      "रिश्वत", "भ्रष्टाचार", "बेटिंग", "सट्टा"]),
    ("Municipal Governance & Urban Infrastructure", "waste_management_failure", "High",
     ["कचरा", "कूड़ा", "सफाई नहीं", "सफाई व्यवस्था", "गंदगी", "स्वच्छता"]),
    ("Municipal Governance & Urban Infrastructure", "drainage_failure", "High",
     ["नाली", "नाला", "बजबजा", "सीवर"]),
    ("Education & Schools", "school_issue_auto", "Medium",
     ["स्कूल", "शिक्षक", "टीचर", "परीक्षा", "नकल", "परीक्षार्थी", "प्रिंसिपल", "मध्यान"]),
    ("Healthcare & Public Health", "health_facility_issue_auto", "Medium",
     ["अस्पताल", "स्वास्थ्य", "मरीज", "डॉक्टर", "एचआईवी", "hiv", "बर्ड फ्लू", "स्वाइन फ्लू",
      "वैक्सीन", "निरीक्षण", "एनक्वास", "दवा"]),
    ("Water Supply & Sanitation", "water_supply_issue_auto", "Medium",
     ["पानी", "जलसंकट", "बोरवेल", "टंकी", "टैंकर", "पाइपलाइन"]),
    ("Municipal Governance & Urban Infrastructure", "municipal_issue_auto", "Medium",
     ["नगर निगम", "नगर पंचायत", "निगम", "पालिका", "सड़क", "पुल", "अंडरब्रिज",
      "डामरीकरण", "गुमटी", "अतिक्रमण", "टेंडर", "मेयर", "महापौर", "पार्षद"]),
    ("Public Protest & Citizen Grievance", "protest_grievance_auto", "Medium",
     ["हड़ताल", "धरना", "प्रदर्शन", "ज्ञापन", "घेराव", "बंद", "आंदोलन", "रैली"]),
    ("Agriculture & Farmer Welfare", "farmer_grievance_auto", "Medium",
     ["किसान", "सब्सिडी", "आदान सहायता", "फसल", "मंडी"]),
    ("Wildlife & Forest Governance", "wildlife_issue_auto", "Low",
     ["हाथी", "वन विभाग", "वन्यजीव", "वनकर्मी", "तेंदुआ", "बाघ"]),
    ("Public Safety & Infrastructure Hazards", "safety_hazard_auto", "Medium",
     ["बिजली पोल", "ट्रांसफार्मर", "करंट", "ट्रेन इंजन", "रेल पटरी"]),
    ("Administrative Accountability", "admin_accountability_auto", "Medium",
     ["लापरवाही", "निलंबित", "लाइन अटैच", "सस्पेंड", "सीएस नाराज"]),
]

NON_PROBLEM_HINTS = [
    ("Crime & Law and Order", ["गिरफ्तार", "हत्या", "रेप", "दुष्कर्म", "चोरी", "तस्कर", "हेरोइन",
                                "छेड़छाड़", "गैंगरेप", "अपहरण"]),
    ("Politics & Party News", ["भाजपा", "कांग्रेस", "परिसीमन", "विधायक चुनाव"]),
    ("Weather & Seasonal Alert", ["बारिश", "मौसम", "ठंड", "अलर्ट"]),
    ("Cultural / Religious Event", ["शोभायात्रा", "जन्मोत्सव", "उत्सव", "मेला"]),
]


def classify(headline_hi: str) -> dict:
    text = headline_hi

    for category, theme, severity, keywords in RULES:
        if any(kw in text for kw in keywords):
            return dict(
                is_civic_problem=True,
                category=category,
                theme=theme,
                severity=severity,
                summary_en=f"Auto-classified: {category} related story (see Hindi headline for detail).",
            )

    for category, keywords in NON_PROBLEM_HINTS:
        if any(kw in text for kw in keywords):
            return dict(
                is_civic_problem=False,
                category=category,
                theme="non_problem_auto",
                severity="Low",
                summary_en=f"Auto-classified as {category}, not a civic/administrative problem.",
            )

    return dict(
        is_civic_problem=False,
        category="Other / Roundup",
        theme="unclassified_auto",
        severity="Low",
        summary_en="Auto-classifier found no matching pattern; needs a manual/LLM review pass.",
    )
