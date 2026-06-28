from .constants import (
    BOLD, DIM, RESET, CYAN, GREEN, RED,
    STRENGTH_LABELS, STRENGTH_COLORS, BAR_WIDTH,
)


def draw_bar(score: int) -> str:
    """Render a filled/empty progress bar based on score (1–5)."""
    filled = int((score / 5) * BAR_WIDTH)
    bar    = "█" * filled + "░" * (BAR_WIDTH - filled)
    color  = STRENGTH_COLORS[score]
    return f"{color}{bar}{RESET}"


def print_report(result: dict) -> None:
    """Print the full strength report to the terminal."""
    score     = result["score"]
    entropy   = result["entropy"]
    time_est  = result["crack_time"]
    criteria  = result["criteria"]
    color     = STRENGTH_COLORS[score]
    label     = STRENGTH_LABELS[score]

    print()
    print(f"  {BOLD}Password Strength Report{RESET}")
    print(f"  {'─' * 40}")

    # Strength bar + label
    print(f"  {draw_bar(score)}")
    print(f"  {color}{BOLD}{label}{RESET}  (score {score}/5)\n")

    # Criteria checklist
    print(f"  {BOLD}Criteria{RESET}")
    for _, (passed, desc) in criteria.items():
        icon = f"{GREEN}✔{RESET}" if passed else f"{RED}✘{RESET}"
        print(f"    {icon}  {desc}")

    # Stats
    print(f"\n  {BOLD}Stats{RESET}")
    print(f"    Length    : {result['length']} characters")
    print(f"    Entropy   : {entropy} bits")
    print(f"    Crack time: {CYAN}{time_est}{RESET}  (offline, 10B guesses/s)")

    # Actionable tip
    failed = [desc for _, (passed, desc) in criteria.items() if not passed]
    if failed:
        print(f"\n  {DIM}Tip: {failed[0]}{RESET}")

    print()