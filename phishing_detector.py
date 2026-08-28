# PHISHING DETECTOR — STARTER FILE
# Your job: complete the program through the missions.
# Do not delete this comment. Add your own code below.
# Mission 2:
# Display the email information.


sender = "security-alert@school-verification.example"
subject = "URGENT: Your Account Will Be Suspended"
email_body = """
Dear Student,

Your school account has been flagged for suspicious activity.
You must verify your password immediately.

Click the link below to verify your account:
http://school-verification.example/login

Failure to verify your account will result in suspension.

Thank you,
School Security Team
"""

print("PHISHING EMAIL DETECTOR")
print()
print("Sender:")
print(sender)
print()
print("Subject:")
print(subject)
print()
print(email_body)



# MISSION 3:
# DETECT SUSPICIOUS WORDS

suspicious_words = [
    "urgent",
    "verify",
    "password",
    "click",
    "suspended",
    "immediately"
]

email_text = (subject + " " + email_body).lower()
found_indicators = []

print()
print("SUSPICIOUS INDICATORS")

for word in suspicious_words:
    if word in email_text:
        found_indicators.append(word)
        print("[!]", word)
  
# Mission 4:
# Build a risk score 
        
risk_score = len(found_indicators)

if risk_score >= 4:
    risk_level = "HIGH"
elif risk_score >= 2:
    risk_level = "MEDIUM"
else:
    risk_level = "LOW"

print()
print("RISK SCORE:", risk_score)
print("RISK LEVEL:", risk_level)

# Mission 5:
# Test multiple emails

emails = [
    {
        "name": "EMAIL A",
        "subject": "Your account will expire today",
        "body": """
Your account is scheduled for suspension.
Click here to verify your account immediately.
"""
    },
    {
        "name": "EMAIL B",
        "subject": "ITE 403 Week 5 Submission",
        "body": """
Hi Alvin,

I'm checking the submissions for ITE 403.
Your Week 5 activity appears to be missing.
Please review your submission before 3 PM.

Thank you,
Dr. Santos
"""
    },
    {
        "name": "EMAIL C",
        "subject": "Congratulations! You Won!",
        "body": """
You have won ₱50,000.
Send your account information to claim your prize.
"""
    }
]

print()
print("=" * 40)
print("MULTIPLE EMAIL ANALYSIS")
print("=" * 40)

for email in emails:

    email_text = (email["subject"] + " " + email["body"]).lower()

    found_indicators = []

    for word in suspicious_words:
        if word in email_text:
            found_indicators.append(word)

    risk_score = len(found_indicators)

    if risk_score >= 4:
        risk_level = "HIGH"
    elif risk_score >= 2:
        risk_level = "MEDIUM"
    else:
        risk_level = "LOW"

    print()
    print(email["name"])
    print("Subject:", email["subject"])

    print("Suspicious Indicators:")

    if found_indicators:
        for word in found_indicators:
            print("[!]", word)
    else:
        print("None")

    print("Risk Score:", risk_score)
    print("Risk Level:", risk_level)
    


# Mission 6:
# Spear-phishing analysis

targeted_email = {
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
}

spear_indicators = []

email_text = (
    targeted_email["sender"] + " " +
    targeted_email["subject"] + " " +
    targeted_email["body"]
).lower()

if "alvin" in email_text:
    spear_indicators.append("Specific victim name")

if "ite 403" in email_text and "week 5" in email_text:
    spear_indicators.append("Specific course and activity")

print()
print("=" * 40)
print("SPEAR-PHISHING ANALYSIS")
print("=" * 40)

print()
print("Sender:", targeted_email["sender"])
print("Subject:", targeted_email["subject"])

print()
print("SPEAR-PHISHING INDICATORS")

for indicator in spear_indicators:
    print("[!]", indicator)

print()
print("Total Indicators:", len(spear_indicators))