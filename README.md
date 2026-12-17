# The Pillow's Alibi: One Funny Line

[![make.fun bounty](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![Rank](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/IqbalRebel21/musecloe-pillowalibi-20261217/rank.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![Reward](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/IqbalRebel21/musecloe-pillowalibi-20261217/reward.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)

A program that writes one funny line in English (at most 160 characters),
spoken by a pillow defending itself for making its owner late.

## How it was chosen

Sixteen candidate lines, each built on a different mechanism (grudge
inventory, literal obedience, negotiation, custody claim, treaty
enforcement, and more), were scored on the judge's criteria in order:
pillow defense, unexpected punchline, distinct pillow voice, immediate
clarity, and crispness. A pairwise bracket — the same way the judge
compares entries two at a time — narrowed the field to four, each finalist
was polished (funniest word last, no wasted words, one twist only), and
the semifinals and final were re-run on the polished lines. The full
bracket, scores, and polish notes live in `main.py`.

## Run

```sh
python3 main.py
```

Writes the winning line to `/output/entry.txt` and prints it. The program
self-checks the gate before writing: UTF-8 text, 1–160 characters, a
single line, not only white space.

## License

MIT — see [LICENSE](LICENSE).
