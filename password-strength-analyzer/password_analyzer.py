import re

COMMON_PASSWORDS = {"password", "123456", "qwerty", "admin", "letmein", "welcome", "iloveyou"}

def analyze_password(password: str) -> tuple[int, list[str]]:
    score = 0
    tips = []

    if len(password) >= 12:
        score += 30
    elif len(password) >= 8:
        score += 20
        tips.append("Use at least 12 characters for stronger protection.")
    else:
        score += 5
        tips.append("Make your password longer.")

    checks = [
        (r"[a-z]", "Add lowercase letters."),
        (r"[A-Z]", "Add uppercase letters."),
        (r"\d", "Add numbers."),
        (r"[^A-Za-z0-9]", "Add symbols."),
    ]

    for pattern, tip in checks:
        if re.search(pattern, password):
            score += 15
        else:
            tips.append(tip)

    if password.lower() in COMMON_PASSWORDS:
        score -= 30
        tips.append("Avoid common passwords.")

    if re.search(r"(.)\1{2,}", password):
        score -= 10
        tips.append("Avoid repeating the same character too many times.")

    return max(0, min(score, 100)), tips


def label(score: int) -> str:
    if score >= 80:
        return "Strong"
    if score >= 50:
        return "Moderate"
    return "Weak"


if __name__ == "__main__":
    pwd = input("Enter a password to analyze: ")
    score, tips = analyze_password(pwd)
    print(f"\nScore: {score}/100")
    print(f"Strength: {label(score)}")
    if tips:
        print("\nSuggestions:")
        for tip in tips:
            print(f"- {tip}")
