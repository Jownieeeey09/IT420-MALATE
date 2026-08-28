# PHISHING DETECTOR — STARTER FILE
# Your job: complete the program through the missions.
# Do not delete this comment. Add your own code below.


# PHISHING DETECTOR — FINAL MISSION
# Security Analyst Report

suspicious_words = [
    "urgent",
    "verify",
    "password",
    "click",
    "suspended",
    "immediately"
]

emails = [
    {
        "name": "EMAIL A",
        "sender": "security-alert@school-verification.example",
        "subject": "URGENT: Your Account Will Be Suspended",
        "body": """
Dear Student,

Your school account has been flagged for suspicious activity.

You must verify your password immediately.

Click the link below to verify your account:

http://school-verification.example/login

Failure to verify your account will result in suspension.

Thank you,
School Security Team
"""
    },

    {
        "name": "EMAIL B",
        "sender": "maria.santos@university-example.edu",
        "subject": "ITE 403 - Missing Activity",
        "body": """
Hi Alvin,

I'm checking the submissions for our ITE 403 class.

Your Week 5 activity appears to be missing from the submission list.

Please review your submission here:

[LINK]

I need to finalize the grades today.

Thank you,
Dr. Maria Santos
"""
    },

    {
        "name": "EMAIL C",
        "sender": "winner@prize-example.com",
        "subject": "Congratulations! You Won!",
        "body": """
Congratulations!

You have won ₱50,000.

Send your account information to claim your prize.

Click the link below immediately.
"""
    }
]


for email in emails:

    email_text = (
        email["sender"] + " " +
        email["subject"] + " " +
        email["body"]
    ).lower()

    indicators = []

    # Original suspicious words
    for word in suspicious_words:
        if word in email_text:
            indicators.append(word)

    # New detection rules

    if "account information" in email_text or "enter your password" in email_text:
        indicators.append("credential request")

    if "http://" in email_text or "https://" in email_text or "[link]" in email_text:
        indicators.append("suspicious link")

    if "won" in email_text or "prize" in email_text or "₱" in email_text:
        indicators.append("prize/reward language")

    # Spear-phishing indicators
    if "alvin" in email_text:
        indicators.append("specific victim name")

    if "ite 403" in email_text and "week 5" in email_text:
        indicators.append("specific course and activity")

    # Risk score
    risk_score = len(indicators)

    if risk_score >= 6:
        risk_level = "HIGH"
    elif risk_score >= 3:
        risk_level = "MEDIUM"
    else:
        risk_level = "LOW"

    # Possible attack
    if "alvin" in email_text and "ite 403" in email_text:
        attack = "Spear Phishing"
    elif risk_score >= 3:
        attack = "Phishing"
    else:
        attack = "Other"

    # Recommendation
    if risk_level == "HIGH":
        recommendation = "Do not click links or provide information. Report the email."
    elif risk_level == "MEDIUM":
        recommendation = "Be cautious and verify the sender before taking action."
    else:
        recommendation = "No major warning signs detected. Remain cautious."

    # Display report

    print()
    print(email["name"])
    print()
    print("Sender:")
    print(email["sender"])

    print()
    print("Subject:")
    print(email["subject"])

    print()
    print("INDICATORS FOUND")

    if indicators:
        for indicator in indicators:
            print("[!]", indicator)
    else:
        print("No indicators found.")

    print()
    print("RISK SCORE:", risk_score)
    print("RISK LEVEL:", risk_level)

    print()
    print("POSSIBLE ATTACK:")
    print(attack)

    print()
    print("RECOMMENDATION:")
    print(recommendation)
