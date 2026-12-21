"""An apology to an alarm clock that lost to a dream promotion.

Entry for the make.fun bounty 'Funniest One-Line Excuse for
Hitting Snooze' (anhtan7d123, December 2026 run). The brief
asks for a single English sentence that explains, funnily,
why the snooze button got pressed yet again this morning.

The excuse chosen here treats the dream as a rival employer.
Mid-dream, the sleeper has just been promoted, so waking up
would mean resigning from the better-paying imaginary job in
order to attend the real one. Pressing snooze becomes an act
of financial prudence rather than laziness, which is exactly
the kind of reasoning a half-asleep brain finds airtight.
"""

from pathlib import Path

ENTRY = (
    "Sorry, alarm - I hit snooze because my dream had just promoted me, "
    "and quitting a better job to attend this one felt financially irresponsible."
)


def promotion_logic_holds(line: str) -> bool:
    """Check the excuse still runs on dream-career logic.

    The line only works if it apologises to the alarm itself,
    if the dream promotion is named as the reason for the
    snooze, and if the closing verdict frames staying asleep
    as the financially responsible choice. It must also stay
    a single line, because the bounty asks for one line only.
    """
    return (
        line.startswith("Sorry, alarm")
        and "promoted me" in line
        and "financially irresponsible" in line
        and "\n" not in line
    )


def snooze_count_phrase() -> str:
    """Return the apology's opening address to the alarm.

    Addressing the alarm directly, rather than a boss or a
    partner, is what makes the excuse feel confessed to the
    one witness who was actually there. This helper pins the
    opening words so the apology never drifts into a generic
    sorry that could belong to any late-morning excuse.
    """
    return ENTRY.split(" - ")[0]


def dream_job_title() -> str:
    """Return the job the dream handed out, in three words.

    The promotion is the engine of the whole excuse, so this
    helper isolates the phrase for checking: a later edit that
    softens the promotion into a mere raise would break the
    joke, and this slice makes that kind of drift obvious.
    """
    start = ENTRY.index("promoted me")
    return ENTRY[start:start + len("promoted me")]


def main() -> None:
    assert promotion_logic_holds(ENTRY), "the dream promotion logic must hold"
    assert dream_job_title() == "promoted me"
    assert snooze_count_phrase() == "Sorry, alarm"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
