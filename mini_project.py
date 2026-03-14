risk_scores = {
    "failed_login": 3,
    "malware": 8,
    "breach": 10,
    "attack": 7
}

word_counts = {
    "failed_login": 0,
    "malware": 0,
    "breach": 0,
    "attack": 0
}

alert_count = 0
high_risk_count = 0

with open("logs.txt", "r") as file:
    for line in file:
        line = line.strip()

        for word in risk_scores:
            if word in line:
                score = risk_scores[word]
                word_counts[word] += 1
                alert_count += 1

                if score >= 8:
                    print(f"HIGH RISK: '{word}' found in -> {line} (score={score})")
                    high_risk_count += 1
                else:
                    print(f"ALERT: '{word}' found in -> {line} (score={score})")

                break

print(f"\nTotal alerts: {alert_count}")
print("Counts by suspicious word:")

for word in word_counts:
    print(f"{word}: {word_counts[word]}")

print(f"\nHigh-risk alerts: {high_risk_count}")
