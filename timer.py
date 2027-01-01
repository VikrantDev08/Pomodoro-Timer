#!/usr/bin/env python3
"""A small command-line focus and break timer with daily history."""

import argparse
import json
import time
from datetime import date
from pathlib import Path


DATA_FILE = Path(__file__).with_name("sessions.json")
DEFAULT_MINUTES = {"focus": 25, "break": 5}


def load_sessions():
    if not DATA_FILE.exists():
        return {}
    try:
        with DATA_FILE.open(encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, dict):
            raise ValueError("expected a JSON object")
        return data
    except (json.JSONDecodeError, OSError, ValueError) as exc:
        raise SystemExit(f"Could not read {DATA_FILE.name}: {exc}")


def save_completed_session(kind, minutes):
    sessions = load_sessions()
    today = date.today().isoformat()
    day = sessions.setdefault(today, {"focus_minutes": 0, "break_minutes": 0, "sessions": 0})
    day.setdefault("focus_minutes", 0)
    day.setdefault("break_minutes", 0)
    day.setdefault("sessions", 0)
    day[f"{kind}_minutes"] += minutes
    day["sessions"] += 1
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(sessions, file, indent=2)
        file.write("\n")


def run_timer(kind, minutes):
    seconds = minutes * 60
    print(f"Starting a {minutes}-minute {kind} session. Press Ctrl+C to stop.")
    try:
        while seconds:
            remaining = seconds - 1
            print(f"\rTime remaining: {remaining // 60:02d}:{remaining % 60:02d}", end="", flush=True)
            time.sleep(1)
            seconds -= 1
    except KeyboardInterrupt:
        print("\nSession stopped; it was not added to your history.")
        return
    print("\rTime remaining: 00:00       \nSession complete!")
    save_completed_session(kind, minutes)
    print(f"Saved to {DATA_FILE.name}.")


def show_summary():
    sessions = load_sessions()
    if not sessions:
        print("No completed sessions yet. Start one with: python timer.py focus")
        return

    total_focus = total_break = total_sessions = 0
    print("Study history (daily totals)")
    print("Date        Focus   Break   Sessions")
    print("----------  ------  ------  --------")
    for day_key in sorted(sessions):
        day = sessions[day_key]
        focus = int(day.get("focus_minutes", 0))
        rest = int(day.get("break_minutes", 0))
        count = int(day.get("sessions", 0))
        print(f"{day_key}  {focus:>4} min  {rest:>4} min  {count:>8}")
        total_focus += focus
        total_break += rest
        total_sessions += count
    print(f"Total: {total_focus} focus minutes, {total_break} break minutes, {total_sessions} sessions")


def main():
    parser = argparse.ArgumentParser(description="Run focus and break sessions and track your daily totals.")
    subparsers = parser.add_subparsers(dest="command", required=True)
    for kind in ("focus", "break"):
        command = subparsers.add_parser(kind, help=f"start a {kind} timer")
        command.add_argument("--minutes", type=int, default=DEFAULT_MINUTES[kind], metavar="N",
                             help=f"session length in minutes (default: {DEFAULT_MINUTES[kind]})")
    subparsers.add_parser("summary", help="show your saved study history")
    args = parser.parse_args()

    if args.command == "summary":
        show_summary()
    elif args.minutes < 1:
        parser.error("--minutes must be at least 1")
    else:
        run_timer(args.command, args.minutes)


if __name__ == "__main__":
    main()
