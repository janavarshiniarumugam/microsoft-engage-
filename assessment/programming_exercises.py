"""
Challenge #28 - Engage / Student Developer Programs (Microsoft)
Domain 2 - Software Development & Cloud Technologies | Week 1 Practice

Five beginner conditional/loop exercises + one debugging fix (empty-list average),
with automated self-checks.
"""


# Exercise 1: Classify number sign (if/elif/else, including zero edge case)
def classify_sign(n: int) -> str:
    if n > 0:
        return "Positive"
    elif n < 0:
        return "Negative"
    return "Zero"


# Exercise 2: Leap year checker (compound boolean condition)
def is_leap_year(year: int) -> bool:
    return (year % 4 == 0) and (year % 100 != 0 or year % 400 == 0)


# Exercise 3: Factorial using a loop (n! = 1 * 2 * ... * n)
def factorial(n: int) -> int:
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


# Exercise 4: FizzBuzz from 1 to n (for loop + if/elif/else ordering)
def fizzbuzz(n: int) -> list[str]:
    out = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            out.append("FizzBuzz")
        elif i % 3 == 0:
            out.append("Fizz")
        elif i % 5 == 0:
            out.append("Buzz")
        else:
            out.append(str(i))
    return out


# Exercise 5: Reverse a string using a loop (without slicing shortcut)
def reverse_string(text: str) -> str:
    reversed_text = ""
    for ch in text:
        reversed_text = ch + reversed_text
    return reversed_text


# Debugging Exercise: Fix ZeroDivisionError when computing average of empty list
def safe_average(numbers: list[int | float]) -> float:
    if not numbers:
        return 0.0
    return round(sum(numbers) / len(numbers), 2)


def run_checks() -> None:
    checks = [
        ("Ex1 Sign (12)", classify_sign(12), "Positive"),
        ("Ex1 Sign (-5)", classify_sign(-5), "Negative"),
        ("Ex1 Sign (0 - edge case)", classify_sign(0), "Zero"),
        ("Ex2 Leap Year (2024)", is_leap_year(2024), True),
        ("Ex2 Leap Year (1900)", is_leap_year(1900), False),
        ("Ex2 Leap Year (2000)", is_leap_year(2000), True),
        ("Ex3 Factorial (5)", factorial(5), 120),
        ("Ex4 FizzBuzz (1..5)", fizzbuzz(5), ["1", "2", "Fizz", "4", "Buzz"]),
        ("Ex5 Reverse ('Engage')", reverse_string("Engage"), "egagnE"),
        ("Debug Fixed Avg ([3,4,6])", safe_average([3, 4, 6]), 4.33),
        ("Debug Fixed Avg ([])", safe_average([]), 0.0),
    ]

    print("=== Week 1 Programming & Debugging Exercises (Self-Checks) ===")
    passed = 0
    for label, actual, expected in checks:
        ok = actual == expected
        if ok:
            passed += 1
        tag = "[PASS]" if ok else "[FAIL]"
        print(f"{tag} {label:<28} -> output={actual!r} (expected={expected!r})")

    print(f"\nSummary: {passed}/{len(checks)} exercise checks passed.")


if __name__ == "__main__":
    run_checks()
