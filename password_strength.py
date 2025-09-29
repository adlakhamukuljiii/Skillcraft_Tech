import argparse
import re
from dataclasses import dataclass
from typing import List, Tuple


SPECIAL_CHAR_PATTERN = r"[~`!@#$%^&*()\-_=+\[\]{}|;:'\",.<>/?]"


COMMON_PASSWORDS = {
    "password",
    "123456",
    "123456789",
    "qwerty",
    "abc123",
    "letmein",
    "admin",
    "welcome",
    "iloveyou",
    "monkey",
}


@dataclass
class PasswordAssessment:
    score: int
    verdict: str
    suggestions: List[str]


def clamp(value: int, minimum: int, maximum: int) -> int:
    if value < minimum:
        return minimum
    if value > maximum:
        return maximum
    return value


def evaluate_password(password: str) -> PasswordAssessment:
    suggestions: List[str] = []

    if not password:
        return PasswordAssessment(score=0, verdict="Very Weak", suggestions=[
            "Use a longer passphrase (at least 12–16 characters).",
            "Include uppercase, lowercase, numbers, and special characters.",
        ])

    score = 0

    # Length scoring (max 40)
    length = len(password)
    if length < 8:
        score += 5
        suggestions.append("Use at least 8 characters; 12+ is better.")
    elif 8 <= length < 12:
        score += 20
    elif 12 <= length < 16:
        score += 30
    else:
        score += 40

    # Character variety (max 40)
    has_lower = any(c.islower() for c in password)
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = re.search(SPECIAL_CHAR_PATTERN, password) is not None

    variety_points = 0
    for present in (has_lower, has_upper, has_digit, has_special):
        if present:
            variety_points += 10
    score += variety_points

    if not has_lower:
        suggestions.append("Add lowercase letters.")
    if not has_upper:
        suggestions.append("Add uppercase letters.")
    if not has_digit:
        suggestions.append("Include numbers.")
    if not has_special:
        suggestions.append("Include special characters (e.g., !@#...).")

    # Repetition / sequences penalty (up to -15)
    if re.search(r"(.)\1{2,}", password):  # three or more same chars in a row
        score -= 10
        suggestions.append("Avoid repeating the same character multiple times.")
    if re.search(r"0123|1234|2345|3456|4567|5678|6789|7890", password) or \
       re.search(r"abcd|bcde|cdef|defg|efgh|fghi|ghij|hijk|ijkl|jklm|klmn|lmno|mnop|nopq|opqr|pqrs|qrst|rstu|stuv|tuvw|uvwx|vwxy|wxyz", password, re.IGNORECASE):
        score -= 5
        suggestions.append("Avoid common sequences (e.g., 1234, abcd).")

    # Common password penalty (up to -30)
    if password.lower() in COMMON_PASSWORDS:
        score -= 30
        suggestions.append("Do not use common passwords.")

    # Cap score between 0 and 100
    score = clamp(score, 0, 100)

    verdict = _verdict_from_score(score)

    # De-duplicate suggestions while preserving order
    seen = set()
    unique_suggestions: List[str] = []
    for tip in suggestions:
        if tip not in seen:
            unique_suggestions.append(tip)
            seen.add(tip)

    return PasswordAssessment(score=score, verdict=verdict, suggestions=unique_suggestions)


def _verdict_from_score(score: int) -> str:
    if score >= 85:
        return "Excellent"
    if score >= 70:
        return "Strong"
    if score >= 55:
        return "Good"
    if score >= 40:
        return "Fair"
    return "Very Weak"


def format_assessment(assessment: PasswordAssessment) -> str:
    suggestions_block = "\n".join(f"- {s}" for s in assessment.suggestions) if assessment.suggestions else "(No suggestions)"
    return (
        f"Score: {assessment.score}/100\n"
        f"Verdict: {assessment.verdict}\n"
        f"Suggestions:\n{suggestions_block}"
    )


def parse_args() -> Tuple[str, bool]:
    parser = argparse.ArgumentParser(
        description="Assess the strength of a password based on length, character variety, and patterns.",
    )
    parser.add_argument(
        "password",
        nargs="?",
        help="Password to assess. If omitted, you will be prompted securely.",
    )
    parser.add_argument(
        "--no-echo",
        action="store_true",
        help="Prompt for the password without echoing characters (recommended).",
    )
    args = parser.parse_args()
    return args.password or "", args.no_echo


def prompt_password(no_echo: bool) -> str:
    try:
        if no_echo:
            import getpass
            return getpass.getpass("Enter password: ")
        return input("Enter password: ")
    except KeyboardInterrupt:
        print("\nCancelled.")
        return ""


def main() -> None:
    provided_password, no_echo = parse_args()
    password = provided_password if provided_password else prompt_password(no_echo)
    assessment = evaluate_password(password)
    print(format_assessment(assessment))


if __name__ == "__main__":
    main()


