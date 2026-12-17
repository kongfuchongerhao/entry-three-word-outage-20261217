#!/usr/bin/env python3
"""The Funniest Three-Word Production Outage Alert -- entry.

Writes one line to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output) and echoes it to stdout.

Form first, per the brief: exactly three words of alert, then a
brief parenthetical reason, all inside 140 characters. The joke
is personification with a grudge: the database is not failing,
it is refusing -- it read Friday's migration and voted no. Every
on-call engineer has shipped that migration; the alert reads
like a real banner that happens to be funny.
"""
import os

LINE = "Database Said No (it read Friday's migration)"
MAX_CHARS = 140


def validate(line: str) -> int:
    assert "\n" not in line
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    alert, sep, reason = line.partition(" (")
    assert sep and reason.endswith(")"), line
    assert len(alert.split()) == 3, alert  # three-word alert, no more
    assert 1 <= len(reason[:-1].split()) <= 6, reason
    return len(line)


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
