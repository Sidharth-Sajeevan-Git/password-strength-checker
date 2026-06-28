import re
import math
from .constants import COMMON_PASSWORDS


def check_criteria(password: str) -> dict:
    """
    Evaluate a password against 6 security criteria.
    Returns a dict of { key: (passed: bool, description: str) }
    """
    return {
        "length":    (len(password) >= 12,                        "At least 12 characters"),
        "uppercase": (bool(re.search(r"[A-Z]", password)),        "Uppercase letter (A–Z)"),
        "lowercase": (bool(re.search(r"[a-z]", password)),        "Lowercase letter (a–z)"),
        "digit":     (bool(re.search(r"[0-9]", password)),        "At least one number"),
        "symbol":    (bool(re.search(r"[^a-zA-Z0-9]", password)), "Special character (!@#…)"),
        "no_repeat": (not bool(re.search(r"(.)\1{2,}", password)), "No 3+ repeated characters"),
    }


def calc_entropy(password: str) -> float:
    """
    Calculate password entropy in bits.
    entropy = length × log₂(pool_size)
    Pool size grows with each character type used.
    """
    pool = 0
    if re.search(r"[a-z]", password): pool += 26
    if re.search(r"[A-Z]", password): pool += 26
    if re.search(r"[0-9]", password): pool += 10
    if re.search(r"[^a-zA-Z0-9]", password): pool += 32
    return round(len(password) * math.log2(pool), 1) if pool else 0.0


def crack_time(bits: float) -> str:
    """
    Estimate time to crack based on entropy.
    Assumes 10 billion guesses/second (realistic offline GPU attack).
    """
    guesses = 2 ** bits
    secs = guesses / 1e10
    if secs < 1:               return "Instant"
    if secs < 60:              return f"~{secs:.0f} seconds"
    if secs < 3600:            return f"~{secs / 60:.0f} minutes"
    if secs < 86400:           return f"~{secs / 3600:.0f} hours"
    if secs < 365 * 86400:    return f"~{secs / 86400:.0f} days"
    if secs < 1e6 * 365 * 86400: return f"~{secs / (365 * 86400):.0f} years"
    return "Centuries+"


def score_password(password: str, criteria: dict) -> int:
    """
    Return a strength score from 1 (weakest) to 5 (strongest).
    Common or very short passwords are immediately scored 1.
    """
    if password.lower() in COMMON_PASSWORDS or len(password) < 6:
        return 1

    passed = sum(1 for ok, _ in criteria.values() if ok)

    if passed <= 1: return 1
    if passed == 2: return 2
    if passed == 3: return 3
    if passed == 4: return 4
    return 5


def analyze(password: str) -> dict:
    """
    Run full analysis on a password.
    Returns a result dict with score, label, entropy, crack_time, criteria.
    """
    if not password:
        return {
            "password":   password,
            "score":      1,
            "entropy":    0.0,
            "crack_time": "Instant",
            "criteria":   check_criteria(password),
            "length":     0,
        }

    criteria  = check_criteria(password)
    score     = score_password(password, criteria)
    entropy   = calc_entropy(password)
    time_est  = crack_time(entropy)

    return {
        "password":   password,
        "score":      score,
        "entropy":    entropy,
        "crack_time": time_est,
        "criteria":   criteria,
        "length":     len(password),
    }