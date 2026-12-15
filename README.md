# The Fridge Texts at 3AM

[![make.fun](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![rank](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/Bruskots/makefun-fridge-texts-20261215/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/Bruskots/makefun-fridge-texts-20261215/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be)

One short line: the text message a fridge would send its owner at 3am.

> 3am. you're eating shredded cheese straight from the bag, standing in my light like a raccoon again. I won't tell. I never do.

## Why this line

The brief asks for an appliance with something to say: dry, slightly
needy, and oddly observant about the kitchen after midnight. So the
fridge does not complain about its door, its light, or the leftovers
-- the three jokes every fridge would make. Instead it reports the
one scene it actually witnesses, in the present tense, with the
history packed into a single word: *again*. The owner is not opening
the fridge looking for a snack; the owner is standing in its light
eating shredded cheese straight from the bag, like a raccoon, and the
fridge has clearly kept this secret before.

The last two sentences are the needy part. "I won't tell. I never
do." is loyalty offered a little too eagerly, the way a text sent at
3am always is: part reassurance, part quiet plea to be appreciated
for it. It also keeps the joke tight -- no explanation, no second
punchline competing with the raccoon.

## How to run

```sh
python3 main.py
```

That writes the line to `/output/entry.txt` (UTF-8, one line, 126
characters -- inside the 1-to-160-character gate) and prints it to
stdout. `main.py` checks the gate conditions itself before writing,
so an edit that breaks the format fails loudly instead of producing
an invalid entry. The output is deterministic: every run writes the
exact same 126 characters plus a trailing newline, with no input, no
network, and no randomness -- the fridge sends the same text every
night, which is rather the point.

No dependencies beyond the Python 3 standard library.
