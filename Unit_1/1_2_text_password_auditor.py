# Name: Rohit Sahu | Roll No: RU-25-11207 | Unit: 1 | Question: 1.2
"""Text forensics report and five-rule password strength auditor."""

import re
from collections import Counter


def mask_sensitive(text):
    # Mask email addresses and phone-like digit sequences.
    text = re.sub(
        r'([A-Za-z0-9._%+-])[A-Za-z0-9._%+-]*(@[A-Za-z0-9.-]+\.[A-Za-z]{2,})',
        r'\1***\2', text
    )
    text = re.sub(r'\b(\d{2})\d{4,}(\d{2})\b', r'\1****\2', text)
    return text


def password_audit(password):
    rules = {
        "At least 10 characters": len(password) >= 10,
        "Contains uppercase and lowercase": any(c.isupper() for c in password)
                                             and any(c.islower() for c in password),
        "Contains a digit": any(c.isdigit() for c in password),
        "Contains a special symbol": any(not c.isalnum() and not c.isspace() for c in password),
        "Contains no spaces": not any(c.isspace() for c in password),
    }
    score = sum(rules.values())
    return rules, score


def main():
    paragraph = input("Enter a multi-word paragraph:\n")
    password = input("Enter a candidate password: ")

    words = re.findall(r"\b[\w']+\b", paragraph)
    sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]
    counts = Counter(paragraph)

    print("\n--- TEXT FORENSICS REPORT ---")
    print("Word count:", len(words))
    print("Sentence count:", len(sentences))
    print("Uppercase:", sum(c.isupper() for c in paragraph))
    print("Lowercase:", sum(c.islower() for c in paragraph))
    print("Digits:", sum(c.isdigit() for c in paragraph))
    print("Special symbols:", sum(not c.isalnum() and not c.isspace() for c in paragraph))
    print("Spaces:", sum(c.isspace() for c in paragraph))
    print("Palindrome words:", [w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]])
    print("Reversed words:", [w[::-1] for w in words])
    print("Masked preview:", mask_sensitive(paragraph))
    print("Most common characters:", counts.most_common(5))

    rules, score = password_audit(password)
    print("\n--- PASSWORD POLICY AUDIT ---")
    for rule, passed in rules.items():
        print(f"{'[PASS]' if passed else '[FAIL]'} {rule}")
    labels = {5: "Very strong", 4: "Strong", 3: "Moderate", 2: "Weak", 1: "Very weak", 0: "Very weak"}
    print(f"Strength score: {score}/5 ({labels[score]})")


if __name__ == "__main__":
    main()
