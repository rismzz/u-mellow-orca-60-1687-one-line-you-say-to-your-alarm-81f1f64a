"""One Line You Say to Your Alarm Clock — one line, muttered half asleep."""

import os

LINE = (
    "Last night's me hired you and he's a known liar; I'm management now, "
    "the blanket has vetoed you, and snooze is company policy."
)


def main() -> None:
    # Gate self-check (kit RULES.txt): UTF-8 text, 1-160 characters,
    # not only whitespace. LINE is 126 characters.
    # The joke: the sleeper fires the alarm's authority on a technicality —
    # last night's self who set it is a known liar, morning self is
    # "management now", the blanket holds a veto, and snooze is reframed
    # as company policy. Bureaucratic escalation, payoff lands last.
    assert 1 <= len(LINE) <= 160 and LINE.strip(), len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
