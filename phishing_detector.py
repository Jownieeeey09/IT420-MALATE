# PHISHING DETECTOR — STARTER FILE
# Your job: complete the program through the missions.
# Do not delete this comment. Add your own code below.


# EMAIL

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


# ORIGINAL INDICATORS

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

for word in suspicious_words:
    if word in email_text:
        found_indicators.append(word)



# NEW DETECTION RULES


if "account information" in email_text or "password" in email_text:
    found_indicators.append("credential request")
if "http://" in email_text or "https://" in email_text or "[link]" in email_text:
    found_indicators.append("suspicious link")
if "won" in email_text or "prize" in email_text or "₱" in email_text:
    found_indicators.append("prize/reward language")



# RISK SCORE

risk_score = len(found_indicators)

if risk_score >= 6:
    risk_level = "HIGH"
elif risk_score >= 3:
    risk_level = "MEDIUM"
else:
    risk_level = "LOW"



# RECOMMENDATION

if risk_level == "HIGH":
    recommendation = "Do not click links or provide personal information. Report the email."
elif risk_level == "MEDIUM":
    recommendation = "Be careful and verify the sender before taking action."
else:
    recommendation = "Stay cautious and verify unexpected messages."


# DISPLAY RESULTS

print("PHISHING EMAIL DETECTOR")
print()
print("Sender:")
print(sender)
print()
print("Subject:")
print(subject)
print()
print("Message:")
print(email_body)
print("SUSPICIOUS INDICATORS")
print()

for indicator in found_indicators:
    print("[!]", indicator)

print()
print("RISK SCORE:", risk_score)
print("RISK LEVEL:", risk_level)

print()
print("RECOMMENDATION:")
print(recommendation)