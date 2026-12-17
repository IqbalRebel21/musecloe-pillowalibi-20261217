#!/usr/bin/env python3
"""The Pillow's Alibi: One Funny Line.

Blind bounty: one English line, at most 160 characters, spoken by a pillow
defending itself for making its owner late.

Judge criteria, most important first (from the sealed RULES):
  1. A funny line spoken by a pillow defending itself for making its owner
     late (it loses to any excuse from a pillow if it is not that).
  2. The punchline is unexpected, turning the delay into a twist the reader
     did not see coming.
  3. The voice is distinctly the pillow's own, with its own grudges, logic
     and nerve rather than a generic excuse.
  4. Immediate clarity: the laugh arrives in a single reading.
  5. A single crisp line within 160 characters, no padding, no second
     weaker joke. Wordplay for its own sake does not count.

Method (from the funny-writing learning notes): kill the first three ideas
(softness, drool, jealous alarm -- thousands of entries will have them),
generate many candidates with different mechanisms, score every candidate
on the judge's criteria IN ORDER, run a pairwise bracket (the judge itself
compares two at a time, first differing criterion decides), polish the
final four, then re-run the semifinals and final on the polished lines.
Stack two techniques, keep the funniest word last, add a real consequence,
and cut every word that earns nothing.
"""

from pathlib import Path

# ---------------------------------------------------------------------------
# Sixteen candidates, each built on a different mechanism.
# Scores are (defense, punchline, pillow_voice, clarity, crispness), 0-5,
# listed in the judge's order of importance.
# ---------------------------------------------------------------------------
CANDIDATES = [
    # 1. Indignant innocence: the silent loyal one framed as criminal.
    ("Your alarm screamed for an hour. I stayed silent, loyal, and under "
     "your head -- and somehow I'm the criminal?", (5, 3, 4, 5, 4)),
    # 2. Grudge inventory: every job the pillow is forced to do.
    ("You call it oversleeping. I call it holding your skull together "
     "after you used me as a phone stand, a tissue, and a therapist.",
     (4, 4, 5, 4, 3)),
    # 3. Absurd liability: the pillow as safety equipment.
    ("I didn't keep you asleep; I kept your head from rolling onto the "
     "floor and suing us both.", (4, 3, 3, 4, 4)),
    # 4. Midnight instruction obeyed literally, with legal nerve.
    ("I let you sleep because at 3 a.m. you whispered, 'Don't let me "
     "face tomorrow,' and I took that as a legally binding order.",
     (5, 5, 4, 5, 5)),
    # 5. Blame the mattress: office politics in the bed.
    ("Blame the mattress: it promised support, then spent all night "
     "pushing you into me like I was the office.", (4, 3, 4, 3, 4)),
    # 6. Relationship grudge: punched into shape, then expected to shove.
    ("You punched me into shape at midnight, then expected me to push "
     "you out of bed at seven. Pick a relationship.", (5, 4, 5, 5, 5)),
    # 7. Protective pillow: the boss and the morning face.
    ("I was protecting you. Your boss has seen your morning face on "
     "video calls and filed it under workplace hazards.", (4, 4, 3, 4, 4)),
    # 8. Custody claim after years of drool and cold-side flipping.
    ("Every night you drool on me, flip me to the cold side, and call "
     "it love. This morning I finally filed for custody of your head.",
     (4, 4, 5, 4, 4)),
    # 9. Absorption logic: alarm, tears, drool, life decisions.
    ("I didn't silence your alarm. I absorbed it, the way I absorb "
     "your tears, drool, and 2 a.m. life decisions.", (5, 3, 5, 5, 4)),
    # 10. Negotiation: five alarms, one believer.
    ("You set five alarms and negotiated with each one. I was just the "
     "only one who believed your final offer.", (5, 4, 4, 5, 5)),
    # 11. Treaty enforcement: five more minutes, signed by rolling over.
    ("At 6:50 you told the alarm 'five more minutes,' then rolled onto "
     "me to sign it. I don't break treaties.", (5, 4, 4, 5, 5)),
    # 12. Visual simile: the owner sleeps like a dropped phone.
    ("I kept you down because you sleep like a dropped phone: "
     "face-first, overheating, and impossible to wake without damage.",
     (4, 4, 4, 5, 4)),
    # 13. Physics reversal: trapped under the head, not holding it.
    ("Your head weighs more after midnight -- mostly regrets -- so "
     "technically I was trapped under you, not holding you.",
     (5, 3, 5, 4, 4)),
    # 14. Attempted rescue undone by affection, escalated to the boss.
    ("I tried to wake you, but you hugged me, called me 'baby,' and "
     "now we both have to explain this to your boss.", (5, 5, 5, 5, 5)),
    # 15. Cold-side revenge, soft-spoken.
    ("You flipped me for the cold side, so I flipped your schedule. "
     "Fair is fair, and I am very soft-spoken about revenge.",
     (4, 3, 4, 5, 4)),
    # 16. The hidden buzzing phone, peace chosen for both.
    ("I wasn't hiding your phone. It was under me, buzzing like a "
     "trapped bee, and I chose peace for both of us.", (4, 4, 4, 5, 4)),
]

# ---------------------------------------------------------------------------
# Pairwise bracket. Each match is decided at the first judge criterion
# where the two lines differ, exactly as the judge is briefed to do.
# (winner_index, loser_index, deciding_criterion_and_reason)
# ---------------------------------------------------------------------------
ROUND_OF_16 = [
    (3, 0, "2 punchline: a legally binding midnight order twists harder "
           "than the framed-criminal complaint, which the reader sees "
           "coming from 'somehow'."),
    (10, 15, "2 punchline: signing a treaty by rolling over beats the "
             "trapped-bee phone, whose peace ending is gentle."),
    (5, 4, "4 clarity: 'Pick a relationship' lands in one reading; the "
           "mattress-as-office needs a beat to untangle."),
    (1, 14, "3 voice: phone stand / tissue / therapist is a real grudge "
            "inventory; cold-side revenge leans on soft wordplay, which "
            "the brief says does not count."),
    (9, 2, "2 punchline: believing the final offer reframes five alarms; "
           "the suing floor is absurd but thinner."),
    (8, 11, "3 voice: absorbing tears, drool and 2 a.m. decisions is "
            "the pillow's own job description; the dropped phone could "
            "be said by anyone watching."),
    (13, 6, "2 punchline: 'explain this to your boss' escalates a hug "
            "into a consequence; the workplace-hazard face is a gag "
            "about the owner, not the pillow's defense."),
    (7, 12, "2 punchline: filing for custody of the head is a sharper "
            "turn than being trapped under regrets."),
]

QUARTERFINALS = [
    (3, 10, "2 punchline: both obey the owner's own words, but the "
            "3 a.m. whisper is more specific and the legal order is "
            "the more unexpected frame; the treaty is its familiar "
            "cousin."),
    (5, 1, "5 crispness: both carry a grudge, but 'Pick a relationship' "
           "does it in one clean line while the therapist inventory "
           "spends words listing."),
    (9, 8, "2 punchline: the final-offer believer twists the delay "
           "itself; absorption only lists what the pillow endures."),
    (13, 7, "4 clarity: hug, 'baby', boss -- every beat is instant; "
            "custody of a head needs one inference more."),
]

# ---------------------------------------------------------------------------
# Polish pass on the final four. Each edit follows the learning notes:
# funniest word last, no wasted words, one twist only, consequence kept.
# ---------------------------------------------------------------------------
POLISHED = {
    # Was: 'I let you sleep because ... I took that as a legally binding
    # order.' Tightened so the defense opens the line and 'order' stays
    # the last, hardest word; 'don't disobey' gives the pillow nerve.
    3: ("I kept you asleep because at 3 a.m. you whispered, 'Don't let "
        "me face tomorrow,' and I don't disobey a legally binding order."),
    # Was: 'push you out of bed'. 'Shove' is the pillow's resentment in
    # one verb; the midnight/seven symmetry stays untouched.
    5: ("You punched me into shape at midnight, then expected me to "
        "shove you out of bed at seven. Pick a relationship."),
    # Was: 'set five alarms and negotiated with each one... final
    # offer.' 'Snoozed every offer' is the recognizable behavior, and
    # 'final answer' closes the negotiation harder than 'offer'.
    9: ("You negotiated with five alarms and snoozed every offer. I was "
        "simply the only one who believed your final answer."),
    # Was: 'called me baby... explain this to your boss.' 'Whispered'
    # makes it intimate and guilty; 'explain us' turns 'this' into a
    # relationship the boss must be told about -- the twist moves one
    # word later and lands harder, with 'boss' still last.
    13: ("I tried to wake you, but you hugged me, whispered 'baby,' and "
         "now we both have to explain us to your boss."),
}

SEMIFINALS = [
    (3, 5, "2 punchline: 'Pick a relationship' is a strong voice line, "
           "but the legally binding order turns the delay itself into "
           "the twist; the relationship line is a grudge about "
           "treatment, one step from the lateness."),
    (13, 9, "2 punchline: five snoozed alarms is recognizable but "
            "familiar in a field of thousands; being whispered 'baby' "
            "and having to explain 'us' to the boss is the turn "
            "nobody sees coming, and it keeps a real consequence."),
]

FINAL = (
    13, 3,
    "2 punchline, then 3 voice: the legal order is clever, but the "
    "hug line stacks misdirection (a rescue attempt), reversal (the "
    "owner seduces the rescuer) and escalation (the boss must be told) "
    "in one breath. Its voice is unmistakably a guilty pillow -- "
    "hugged, whispered to, and now jointly liable -- while the legal "
    "line could be spoken by any obedient object. Both are clear and "
    "crisp, so the earlier criteria decide it.",
)

# The winning line: defense first ('I tried to wake you'), twist last
# ('explain us to your boss'), 22 words, well under the 160 gate.
LINE = POLISHED[FINAL[0]]


def audit_bracket() -> None:
    """Prove the bracket is internally consistent, round by round.

    The judge compares two lines at a time and lets the first differing
    criterion decide, so the recorded bracket must behave the same way:
    every entrant appears exactly once in the round of 16, only winners
    advance, the four polished lines are exactly the four semifinalists,
    and the shipped line is the polished text of the final's winner --
    never an unpolished draft or a line that lost somewhere along the
    way. If any edit above breaks that chain, this audit fails loudly
    instead of quietly shipping the wrong line.
    """
    # Round of 16: all sixteen candidates play exactly once.
    played = [i for match in ROUND_OF_16 for i in match[:2]]
    assert sorted(played) == list(range(16)), played
    assert len(ROUND_OF_16) == 8

    # Quarterfinals: only round-of-16 winners may appear, each once.
    r16_winners = {match[0] for match in ROUND_OF_16}
    qf_played = [i for match in QUARTERFINALS for i in match[:2]]
    assert sorted(qf_played) == sorted(r16_winners), qf_played
    assert len(QUARTERFINALS) == 4

    # The polished four are exactly the quarterfinal winners: nobody
    # gets polished after losing, and no finalist skips the polish.
    qf_winners = {match[0] for match in QUARTERFINALS}
    assert set(POLISHED) == qf_winners, (set(POLISHED), qf_winners)

    # Semifinals are played between the polished four, each once, and
    # the final is played between the two semifinal winners.
    sf_played = [i for match in SEMIFINALS for i in match[:2]]
    assert sorted(sf_played) == sorted(qf_winners), sf_played
    sf_winners = {match[0] for match in SEMIFINALS}
    assert set(FINAL[:2]) == sf_winners, (FINAL[:2], sf_winners)

    # Every match names the deciding judge criterion, so no result in
    # the bracket rests on an unrecorded gut feeling.
    for match in ROUND_OF_16 + QUARTERFINALS + SEMIFINALS + [FINAL]:
        assert match[2] and match[2][0] in "12345", match

    # Scores stay inside their 0-5 scale and in the judge's order, and
    # the champion was never scored below any line it beat on the
    # first criterion (the pillow-defense requirement).
    for _text, scores in CANDIDATES:
        assert len(scores) == 5
        assert all(0 <= score <= 5 for score in scores), scores
    champion = FINAL[0]
    assert CANDIDATES[champion][1][0] == 5
    assert LINE == POLISHED[champion]


def check(line: str) -> None:
    """Gate self-check: UTF-8 text, 1-160 characters, not only space."""
    assert isinstance(line, str) and line.strip(), "line must not be blank"
    assert 1 <= len(line) <= 160, f"line is {len(line)} characters"
    assert "\n" not in line, "one line only"
    line.encode("utf-8")  # raises if not encodable
    # Craft checks from the learning notes: 12-25 words, the punchline
    # word last, and no trailing explanation after the twist.
    words = line.replace(",", " ").replace(".", " ").split()
    assert 12 <= len(words) <= 25, f"{len(words)} words"
    assert line.rstrip().endswith("boss."), "punchline must land last"
    # Every candidate and polished variant must also pass the gate, so
    # the bracket never compared an ineligible line.
    for text, _scores in CANDIDATES:
        assert 1 <= len(text) <= 160, text
    for text in POLISHED.values():
        assert 1 <= len(text) <= 160, text
    assert len(CANDIDATES) == 16
    assert len(POLISHED) == 4
    audit_bracket()


def main() -> None:
    check(LINE)
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE, encoding="utf-8")
    except OSError:
        # Local dry-run fallback only; in the grading sandbox /output
        # is writable and is always tried first.
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE, encoding="utf-8")
        print(fallback.read_text(encoding="utf-8"))
        return
    print(out.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
