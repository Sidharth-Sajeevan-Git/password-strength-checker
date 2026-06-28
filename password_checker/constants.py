# ── ANSI color codes ─────────────────────────────────────────────────────────
RED    = "\033[91m"
YELLOW = "\033[93m"
GREEN  = "\033[92m"
CYAN   = "\033[96m"
BOLD   = "\033[1m"
DIM    = "\033[2m"
RESET  = "\033[0m"

# ── Strength metadata ─────────────────────────────────────────────────────────
STRENGTH_LABELS = {
    1: "Very Weak",
    2: "Weak",
    3: "Fair",
    4: "Strong",
    5: "Very Strong",
}

STRENGTH_COLORS = {
    1: RED,
    2: YELLOW,
    3: YELLOW,
    4: GREEN,
    5: GREEN,
}

BAR_WIDTH = 30

# ── Common weak passwords ─────────────────────────────────────────────────────
COMMON_PASSWORDS = {
    "password", "123456", "qwerty", "letmein", "iloveyou", "admin",
    "welcome", "monkey", "dragon", "master", "sunshine", "princess",
    "shadow", "football", "abc123", "pass", "111111", "1234567",
    "12345678", "123456789", "1234567890", "superman", "batman",
    "pokemon", "trustno1", "access", "test", "login", "hello", "guest",
}