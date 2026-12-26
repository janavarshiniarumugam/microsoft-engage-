"""
Challenge #28 - Engage / Student Developer Programs (Microsoft)
Domain 2 - Software Development & Cloud Technologies | Week 1 Baseline Assessment

Interactive 15-question beginner quiz covering:
  1. Variables, Data Types & Input/Output (3 questions)
  2. Conditions and Loops (3 questions)
  3. Logical Thinking (3 questions)
  4. Problem-Solving Fundamentals (3 questions)
  5. Debugging Fundamentals (3 questions)

Saves the student's GENUINE answers and score to results/baseline_result.json
and writes a summary to baseline_results.md.
"""

from datetime import datetime
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = BASE_DIR / "results"
RESULTS_JSON = RESULTS_DIR / "baseline_result.json"
RESULTS_MD = BASE_DIR / "baseline_results.md"

QUESTIONS = [
    # Section 1: Variables, Data Types & Input/Output
    {
        "id": "Q1",
        "section": "Variables, Data Types & Input/Output",
        "prompt": "Which data type best stores a student's name like 'Janavarshini'?",
        "options": {"A": "int", "B": "str", "C": "float", "D": "bool"},
        "answer": "B",
        "note": "Text values in quotes are strings (str).",
    },
    {
        "id": "Q2",
        "section": "Variables, Data Types & Input/Output",
        "prompt": "What does `type(100)` return in Python?",
        "options": {"A": "<class 'str'>", "B": "<class 'int'>", "C": "<class 'float'>", "D": "<class 'bool'>"},
        "answer": "B",
        "note": "100 is a whole number, so its type is int.",
    },
    {
        "id": "Q3",
        "section": "Variables, Data Types & Input/Output",
        "prompt": "If a user types `5` into `x = input('Number: ')`, what is `x + x`?",
        "options": {"A": "10", "B": "'55'", "C": "5", "D": "Error"},
        "answer": "B",
        "note": "input() returns a string, so '5' + '5' joins the text into '55'.",
    },
    # Section 2: Conditions and Loops
    {
        "id": "Q4",
        "section": "Conditions and Loops",
        "prompt": "Which block runs when the `if` condition is False and no `elif` matches?",
        "options": {"A": "for", "B": "else", "C": "while", "D": "return"},
        "answer": "B",
        "note": "The `else` block runs as the fallback when no `if`/`elif` condition is True.",
    },
    {
        "id": "Q5",
        "section": "Conditions and Loops",
        "prompt": "Which loop is best when you do NOT know in advance how many times to repeat?",
        "options": {"A": "while", "B": "print", "C": "elif", "D": "import"},
        "answer": "A",
        "note": "A `while` loop repeats until a condition becomes False.",
    },
    {
        "id": "Q6",
        "section": "Conditions and Loops",
        "prompt": "What keyword immediately stops and exits a loop?",
        "options": {"A": "stop", "B": "exit", "C": "break", "D": "skip"},
        "answer": "C",
        "note": "`break` exits the current loop immediately.",
    },
    # Section 3: Logical Thinking
    {
        "id": "Q7",
        "section": "Logical Thinking",
        "prompt": "What is the result of `True or False`?",
        "options": {"A": "False", "B": "True", "C": "None", "D": "Error"},
        "answer": "B",
        "note": "`or` evaluates to True if at least one side is True.",
    },
    {
        "id": "Q8",
        "section": "Logical Thinking",
        "prompt": "What is the result of `not (5 > 3)`?",
        "options": {"A": "True", "B": "False", "C": "5", "D": "3"},
        "answer": "B",
        "note": "5 > 3 is True, and `not True` is False.",
    },
    {
        "id": "Q9",
        "section": "Logical Thinking",
        "prompt": "A year is a leap year if divisible by 4 AND (not by 100 OR divisible by 400). Is 1900 a leap year?",
        "options": {"A": "Yes", "B": "No", "C": "Only in February", "D": "Cannot tell"},
        "answer": "B",
        "note": "1900 is divisible by 100 but NOT by 400, so it is NOT a leap year.",
    },
    # Section 4: Problem-Solving Fundamentals
    {
        "id": "Q10",
        "section": "Problem-Solving Fundamentals",
        "prompt": "What is the BEST first step before writing code for a problem?",
        "options": {
            "A": "Guess random code",
            "B": "Understand inputs, outputs, and edge cases",
            "C": "Delete old files",
            "D": "Publish to GitHub immediately",
        },
        "answer": "B",
        "note": "Clearly understanding inputs, expected outputs, and edge cases prevents bugs.",
    },
    {
        "id": "Q11",
        "section": "Problem-Solving Fundamentals",
        "prompt": "Breaking one big problem into smaller reusable functions is called:",
        "options": {"A": "Modularization", "B": "Syntax error", "C": "Indentation", "D": "Formatting"},
        "answer": "A",
        "note": "Modularization splits complex code into clean, reusable functions or modules.",
    },
    {
        "id": "Q12",
        "section": "Problem-Solving Fundamentals",
        "prompt": "When testing a function that checks if `n` is Positive, Negative, or Zero, which input is an EDGE CASE?",
        "options": {"A": "n = 10", "B": "n = 0", "C": "n = 25", "D": "n = 100"},
        "answer": "B",
        "note": "0 sits right on the boundary between positive and negative numbers.",
    },
    # Section 5: Debugging Fundamentals
    {
        "id": "Q13",
        "section": "Debugging Fundamentals",
        "prompt": "Dividing `sum(nums) / len(nums)` crashes on an empty list `[]`. Which error occurs?",
        "options": {"A": "NameError", "B": "ZeroDivisionError", "C": "SyntaxError", "D": "KeyError"},
        "answer": "B",
        "note": "len([]) is 0, so dividing by len([]) raises ZeroDivisionError.",
    },
    {
        "id": "Q14",
        "section": "Debugging Fundamentals",
        "prompt": "A `while count < 5:` loop forgets to include `count += 1`. What happens?",
        "options": {
            "A": "An infinite loop (logic bug)",
            "B": "Python fixes it automatically",
            "C": "Hardware failure",
            "D": "Runs exactly 5 times",
        },
        "answer": "A",
        "note": "Because `count` never changes, `count < 5` stays True forever (infinite loop).",
    },
    {
        "id": "Q15",
        "section": "Debugging Fundamentals",
        "prompt": "What is the most helpful thing to read FIRST when Python crashes?",
        "options": {
            "A": "Nothing, restart the laptop",
            "B": "The error message / traceback and line number",
            "C": "Change variable names randomly",
            "D": "Delete the file",
        },
        "answer": "B",
        "note": "The traceback tells you the exact error type and line number where it happened.",
    },
]


def readiness_label(score: int, total: int) -> str:
    pct = (score / total) * 100
    if pct >= 80:
        return "Strong baseline readiness"
    if pct >= 60:
        return "Moderate baseline readiness"
    return "Developing baseline (great starting point for Week 1!)"


def main() -> None:
    print("=== Challenge #28 - Engage / Student Developer Programs (Microsoft) ===")
    print("Week 1 Baseline Assessment (15 Questions)\n")

    student_name = input("Student Name: ").strip() or "Unknown"
    register_no = input("Register Number: ").strip() or "Unknown"

    answers = []
    section_totals = {}
    section_correct = {}
    missed = []

    for q in QUESTIONS:
        print(f"\n[{q['id']} - {q['section']}]")
        print(q["prompt"])
        for key, text in q["options"].items():
            print(f"  {key}) {text}")

        while True:
            choice = input("Your answer (A/B/C/D): ").strip().upper()
            if choice in q["options"]:
                break
            print("Please enter A, B, C, or D.")

        is_ok = choice == q["answer"]
        sec = q["section"]
        section_totals[sec] = section_totals.get(sec, 0) + 1
        section_correct[sec] = section_correct.get(sec, 0) + (1 if is_ok else 0)

        answers.append(
            {
                "id": q["id"],
                "section": sec,
                "chosen": choice,
                "correct": q["answer"],
                "is_correct": is_ok,
            }
        )
        if not is_ok:
            missed.append(
                {
                    "id": q["id"],
                    "chosen": choice,
                    "correct": q["answer"],
                    "note": q["note"],
                }
            )

    score = sum(1 for a in answers if a["is_correct"])
    total = len(QUESTIONS)
    pct = round((score / total) * 100, 1)
    timestamp = datetime.now().isoformat(timespec="seconds")
    label = readiness_label(score, total)

    result = {
        "challenge": "#28 – Engage / Student Developer Programs (Microsoft)",
        "domain": "Domain 2 – Software Development & Cloud Technologies",
        "student_name": student_name,
        "register_number": register_no,
        "timestamp": timestamp,
        "score": score,
        "total": total,
        "percentage": pct,
        "readiness": label,
        "section_breakdown": {
            sec: {"correct": section_correct[sec], "total": section_totals[sec]}
            for sec in section_totals
        },
        "answers": answers,
        "review_notes": missed,
    }

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    RESULTS_JSON.write_text(json.dumps(result, indent=2), encoding="utf-8")

    lines = [
        "# Week 1 Baseline Results - Microsoft Engage",
        "",
        "- **Challenge:** #28 - Engage / Student Developer Programs (Microsoft)",
        f"- **Student:** {student_name} ({register_no})",
        f"- **Completed:** {timestamp}",
        f"- **Score:** {score}/{total} ({pct}%) - {label}",
        "",
        "## Section Breakdown",
        "| Section | Score |",
        "|---------|-------|",
    ]
    for sec, stats in result["section_breakdown"].items():
        lines.append(f"| {sec} | {stats['correct']}/{stats['total']} |")

    lines.extend(["", "## Answers"])
    for a in answers:
        status = "OK" if a["is_correct"] else "MISS"
        lines.append(f"- **{a['id']}**: {a['chosen']} ({status}) - Correct: {a['correct']}")

    if missed:
        lines.extend(["", "## Review Notes"])
        for m in missed:
            lines.append(f"- **{m['id']}**: chose `{m['chosen']}`, correct `{m['correct']}` - {m['note']}")
    else:
        lines.extend(["", "## Review Notes", "- All 15 questions answered correctly!"])

    RESULTS_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print("\n" + "=" * 52)
    print(f"SCORE: {score}/{total} ({pct}%) - {label}")
    print(f"Saved JSON : {RESULTS_JSON}")
    print(f"Saved Notes: {RESULTS_MD}")
    print("=" * 52)


if __name__ == "__main__":
    main()
