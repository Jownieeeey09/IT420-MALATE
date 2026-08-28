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