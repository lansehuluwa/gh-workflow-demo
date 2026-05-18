"""
GitHub Workflow Demo
====================
A simple Python script demonstrating the gh CLI workflow:
  1. Create repo
  2. Clone & pull
  3. Branch, commit, push, PR
  4. Create issues
  5. Browse repo
"""

import datetime


def greet(name: str) -> str:
    """Return a greeting message."""
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    return f"Hello, {name}! Current time: {now}"


def fibonacci(n: int) -> list[int]:
    """Generate first n Fibonacci numbers."""
    if n <= 0:
        return []
    seq = [0, 1]
    while len(seq) < n:
        seq.append(seq[-1] + seq[-2])
    return seq[:n]


if __name__ == "__main__":
    print(greet("GitHub Workflow"))
    print(f"Fibonacci(10): {fibonacci(10)}")
