print("AI security journey starts now")

name = "Colby"
hours = 1
print(name)
print(hours)

threat_word = "attack"
line = "possible attack detected"

if threat_word in line:
    print("Suspicious line found")

words = ["login", "error", "attack", "success"]

for word in words:
    print(word)

print("________________________\n")

events = ["login", "logout", "failed_login"]
print(events[0])

risk_scores = {
    "login": 1,
    "failed_login": 5,
    "attack": 10
}

print(risk_scores["attack"])

print("________________________\n")

log_line = "User admin had 3 failed_login attempts"

if "failed_login" in log_line:
    print("Flag this event")

if "admin" in log_line:
    print("Privileged account mentioned")
