"""
Submission & Review System
Day 13 — Cybersecurity Training Program
Single-file terminal app. No external libraries required.
"""

import os
import datetime

# ── File paths ──────────────────────────────────────────────────────────────
REPORTS_FILE     = "reports.txt"
REVIEWS_FILE     = "reviews.txt"
IMPROVEMENTS_FILE = "improvements.txt"

HOMEWORK_TARGET  = 5   # students should log 3-5 goals; we track toward 5

OWASP_LINK = "https://owasp.org/www-community/Vulnerability_Disclosure"

# ── Helpers ──────────────────────────────────────────────────────────────────

def timestamp():
    """Return current date-time as a readable string."""
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M")


def read_lines(filepath):
    """Return all non-empty lines from a file, or [] if file doesn't exist."""
    if not os.path.exists(filepath):
        return []
    with open(filepath, "r", encoding="utf-8") as f:
        return [line.rstrip("\n") for line in f if line.strip()]


def append_line(filepath, line):
    """Append a single line to a file."""
    with open(filepath, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def count_lines(filepath):
    return len(read_lines(filepath))


def progress_bar(current, total, width=20):
    """Simple ASCII progress bar."""
    filled = int(width * current / total) if total else 0
    bar    = "█" * filled + "░" * (width - filled)
    pct    = int(100 * current / total) if total else 0
    return f"[{bar}] {current}/{total} ({pct}%)"


def separator(char="─", width=60):
    print(char * width)


def pause():
    input("\nPress Enter to return to the menu...")


# ── F1 — Submit Report ────────────────────────────────────────────────────────

def submit_report():
    separator("═")
    print("  SUBMIT REPORT")
    separator("═")

    report_num = count_lines(REPORTS_FILE) + 1

    print(f"\nFilling in Report #{report_num}\n")

    name    = input("  Your name          : ").strip()
    scope   = input("  Target scope       : ").strip()
    tools   = input("  Tools used         : ").strip()
    finding = input("  Key finding        : ").strip()
    impact  = input("  Impact summary     : ").strip()

    # Validate — all fields required
    if not all([name, scope, tools, finding, impact]):
        print("\n  ✗  All fields are required. Report NOT saved.")
        pause()
        return

    ts   = timestamp()
    line = (
        f"[REPORT #{report_num}] | {ts} | Student: {name} | "
        f"Scope: {scope} | Tools: {tools} | "
        f"Finding: {finding} | Impact: {impact}"
    )

    append_line(REPORTS_FILE, line)
    print(f"\n  ✓  Report #{report_num} saved successfully.")
    pause()


# ── F2 — View All Reports ─────────────────────────────────────────────────────

def view_reports():
    separator("═")
    print("  ALL REPORTS")
    separator("═")

    lines = read_lines(REPORTS_FILE)
    if not lines:
        print("\n  No reports submitted yet.")
        pause()
        return

    for line in lines:
        parts = [p.strip() for p in line.split("|")]
        print()
        for part in parts:
            print(f"  {part}")
        separator()

    print(f"\n  Total reports: {len(lines)}")
    pause()


# ── F3 — Add Peer Review ──────────────────────────────────────────────────────

def add_review():
    separator("═")
    print("  ADD PEER REVIEW")
    separator("═")

    lines = read_lines(REPORTS_FILE)
    if not lines:
        print("\n  No reports available to review.")
        pause()
        return

    # Show report list
    print("\n  Available reports:\n")
    for line in lines:
        # First segment is the report tag e.g. [REPORT #1]
        tag = line.split("|")[0].strip()
        # Extract student name
        student_part = next(
            (p.strip() for p in line.split("|") if "Student:" in p), ""
        )
        print(f"    {tag}  —  {student_part}")

    print()
    try:
        num = int(input("  Enter report number to review: ").strip())
    except ValueError:
        print("\n  ✗  Invalid number.")
        pause()
        return

    if num < 1 or num > len(lines):
        print("\n  ✗  Report not found.")
        pause()
        return

    # Show chosen report
    print("\n  ── Report being reviewed ──")
    chosen = lines[num - 1]
    for part in [p.strip() for p in chosen.split("|")]:
        print(f"  {part}")
    separator()

    reviewer  = input("\n  Your name               : ").strip()
    well_done = input("  What was done well      : ").strip()
    improve   = input("  What needs improvement  : ").strip()

    # Score validation
    score = None
    while score is None:
        raw = input("  Score (1-10)            : ").strip()
        try:
            val = int(raw)
            if 1 <= val <= 10:
                score = val
            else:
                print("  ✗  Please enter a number between 1 and 10.")
        except ValueError:
            print("  ✗  Numbers only.")

    if not all([reviewer, well_done, improve]):
        print("\n  ✗  All fields are required. Review NOT saved.")
        pause()
        return

    ts   = timestamp()
    line = (
        f"[REVIEW] | {ts} | For Report #{num} | "
        f"Reviewer: {reviewer} | Well done: {well_done} | "
        f"Improve: {improve} | Score: {score}/10"
    )

    append_line(REVIEWS_FILE, line)
    print(f"\n  ✓  Review for Report #{num} saved successfully.")
    pause()


# ── F4 — View All Reviews ─────────────────────────────────────────────────────

def view_reviews():
    separator("═")
    print("  ALL PEER REVIEWS")
    separator("═")

    lines = read_lines(REVIEWS_FILE)
    if not lines:
        print("\n  No reviews submitted yet.")
        pause()
        return

    for line in lines:
        parts = [p.strip() for p in line.split("|")]
        print()
        for part in parts:
            print(f"  {part}")
        separator()

    print(f"\n  Total reviews: {len(lines)}")
    pause()


# ── F5 — Add Improvement Goal ─────────────────────────────────────────────────

def add_improvement():
    separator("═")
    print("  ADD IMPROVEMENT GOAL")
    separator("═")

    current = count_lines(IMPROVEMENTS_FILE)
    print(f"\n  Goals logged so far : {current}")
    print(f"  Homework target     : {HOMEWORK_TARGET} goals")
    print(f"  Progress            : {progress_bar(current, HOMEWORK_TARGET)}\n")

    if current >= HOMEWORK_TARGET:
        print("  ✓  You have already met the homework target. You can still add more!\n")

    name = input("  Your name    : ").strip()
    goal = input("  Your goal    : ").strip()

    if not all([name, goal]):
        print("\n  ✗  All fields are required. Goal NOT saved.")
        pause()
        return

    ts   = timestamp()
    line = f"[GOAL #{current + 1}] | {ts} | Student: {name} | Goal: {goal}"

    append_line(IMPROVEMENTS_FILE, line)

    new_count = current + 1
    print(f"\n  ✓  Goal #{new_count} saved.")
    print(f"  Progress : {progress_bar(new_count, HOMEWORK_TARGET)}")

    if new_count < 3:
        remaining = 3 - new_count
        print(f"\n  ★  Keep going! Log at least {remaining} more goal(s) to reach the minimum.")
    elif new_count < HOMEWORK_TARGET:
        remaining = HOMEWORK_TARGET - new_count
        print(f"\n  ★  Great! {remaining} more goal(s) to reach the full target.")
    else:
        print("\n  ★  Homework target reached! Well done.")

    pause()


# ── F6 — View Improvement Goals ───────────────────────────────────────────────

def view_improvements():
    separator("═")
    print("  IMPROVEMENT GOALS")
    separator("═")

    lines = read_lines(IMPROVEMENTS_FILE)
    count = len(lines)

    print(f"\n  Progress : {progress_bar(count, HOMEWORK_TARGET)}\n")

    if not lines:
        print("  No goals logged yet.")
        print(f"\n  Reminder: Log {HOMEWORK_TARGET} improvement goals as part of your homework.")
        pause()
        return

    for line in lines:
        parts = [p.strip() for p in line.split("|")]
        print()
        for part in parts:
            print(f"  {part}")
        separator()

    if count < 3:
        print(f"\n  ⚠  Homework reminder: You need at least 3 goals. Please log {3 - count} more.")
    elif count < HOMEWORK_TARGET:
        print(f"\n  ★  Almost there! {HOMEWORK_TARGET - count} more goal(s) to reach the full target.")
    else:
        print(f"\n  ✓  Homework target of {HOMEWORK_TARGET} goals reached!")

    pause()


# ── F7 — Class Dashboard ──────────────────────────────────────────────────────

def class_dashboard():
    separator("═")
    print("  CLASS DASHBOARD")
    separator("═")

    total_reports  = count_lines(REPORTS_FILE)
    total_reviews  = count_lines(REVIEWS_FILE)
    total_goals    = count_lines(IMPROVEMENTS_FILE)

    print(f"""
  ┌─────────────────────────────────────────┐
  │  Reports submitted  : {str(total_reports).ljust(18)} │
  │  Peer reviews done  : {str(total_reviews).ljust(18)} │
  │  Improvement goals  : {str(total_goals).ljust(18)} │
  └─────────────────────────────────────────┘
""")

    print(f"  Homework goal progress ({HOMEWORK_TARGET} goals target):")
    print(f"  {progress_bar(total_goals, HOMEWORK_TARGET)}\n")

    # Quick insight
    if total_reports > 0 and total_reviews == 0:
        print("  ⚠  Reports exist but no peer reviews yet — encourage reviewers!")
    elif total_reviews > 0 and total_goals == 0:
        print("  ⚠  Reviews given but no improvement goals logged yet.")
    elif total_goals >= HOMEWORK_TARGET:
        print("  ✓  Class has met the improvement goal target. Great work!")

    separator()
    print(f"  OWASP Reference:")
    print(f"  {OWASP_LINK}")
    separator()
    print("  Session : Day 13 — Project 1 Submission & Review")
    print("  Homework: Log 3–5 improvement goals after receiving mentor feedback.")
    separator()

    pause()


# ── Main Menu ──────────────────────────────────────────────────────────────────

MENU_ITEMS = [
    ("1", "Submit Report",         submit_report),
    ("2", "View All Reports",      view_reports),
    ("3", "Add Peer Review",       add_review),
    ("4", "View All Reviews",      view_reviews),
    ("5", "Add Improvement Goal",  add_improvement),
    ("6", "View Improvement Goals",view_improvements),
    ("7", "Class Dashboard",       class_dashboard),
    ("8", "Exit",                  None),
]


def print_menu():
    separator("═")
    print("  SUBMISSION & REVIEW SYSTEM  —  Day 13")
    separator("═")
    for key, label, _ in MENU_ITEMS:
        print(f"  [{key}]  {label}")
    separator()


def main():
    while True:
        print_menu()
        choice = input("  Choose an option: ").strip()

        for key, _, handler in MENU_ITEMS:
            if choice == key:
                if handler is None:          # Exit
                    print("\n  Goodbye! Keep learning. 🔐\n")
                    return
                handler()
                break
        else:
            print("\n  ✗  Invalid option. Please choose 1–8.")
            pause()


if __name__ == "__main__":
    main()
