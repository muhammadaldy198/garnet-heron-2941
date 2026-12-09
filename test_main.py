import subprocess
import sys

EXPECTED = "My badge denies me at my own desk every morning, so I clock in like a burglar with dental."
INCUMBENT = "I set my status to 'Do not disturb' in 2019 and have been blissfully undisturbed by work ever since."


def run():
    return subprocess.run(
        [sys.executable, "main.py"], capture_output=True, text=True, timeout=30
    ).stdout


def test_exact_gate_output():
    out = run()
    assert out == EXPECTED + "\n"
    assert out.count("\n") == 1


def test_one_line_and_deadline():
    lines = run().splitlines()
    assert len(lines) == 1
    assert len(lines[0]) <= 280


def test_deterministic():
    assert run() == run()


def test_differs_from_incumbent():
    assert EXPECTED != INCUMBENT
    assert run().strip() != INCUMBENT


def test_pivot_word_last():
    words = run().strip().split()
    assert words[-1] == "dental."
