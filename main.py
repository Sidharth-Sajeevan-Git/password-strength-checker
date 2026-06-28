#!/usr/bin/env python3
"""
Password Strength Checker — entry point.
Run with: python main.py
"""

import sys
import getpass
from password_checker import analyze, print_report
from password_checker.constants import BOLD, DIM, YELLOW, RESET


def main() -> None:
    print(f"\n{BOLD}  🔐 Password Strength Checker{RESET}")
    print(f"  {DIM}Type 'q' to quit  |  Input is hidden while typing{RESET}\n")

    while True:
        try:
            password = getpass.getpass("  Enter password: ")
        except (KeyboardInterrupt, EOFError):
            print(f"\n  {DIM}Exiting.{RESET}\n")
            sys.exit(0)

        if password.lower() == "q":
            print(f"\n  {DIM}Goodbye!{RESET}\n")
            break

        if not password:
            print(f"  {YELLOW}Please enter a password.{RESET}\n")
            continue

        result = analyze(password)
        print_report(result)

        again = input("  Check another? (y/n): ").strip().lower()
        if again != "y":
            print(f"\n  {DIM}Goodbye!{RESET}\n")
            break
        print()


if __name__ == "__main__":
    main()