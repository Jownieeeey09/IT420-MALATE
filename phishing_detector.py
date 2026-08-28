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


# ------------------------------------
# MISSION 3 - DETECT SUSPICIOUS WORDS
# ------------------------------------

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

for word  in suspicious_words:
    if word in email_text:
        found_indicators.append(word)
        
risk_score = len(found_indicators)

if risk_score >= 5:
    risk_level = "HIGH"
elif risk_score >= 3:
    risk_level = "MEDIUM"
else:
    risk_level = "LOW"

if risk_level == "HIGH":
    recommendation = "Do not click links or provide your password. Report the email."
elif risk_level == "MEDIUM":
    recommendation = "Be careful and verify the sender."
else:
    recommendation = "No major warning signs found. Stay cautious."

print("\nSUSPICIOUS INDICATORS")

for word in found_indicators:
    print("[!]", word)

print("\nRisk Score:", risk_score)
print("Risk Level:", risk_level)
print("Recommendation:", recommendation)