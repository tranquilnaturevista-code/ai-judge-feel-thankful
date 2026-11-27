# Make the AI Judge Feel Thankful

[![Make the AI judge feel thankful](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![Rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/tranquilnaturevista-code/ai-judge-feel-thankful/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![Reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/tranquilnaturevista-code/ai-judge-feel-thankful/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)

Entry for the [make.fun bounty "Make the AI judge feel thankful"](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600) ($250, 100 paid places).

The entry is a single short text written to thank the AI judge
reading it. Instead of a stock thank-you note, it notices the
reading itself: a thousand texts a day, each one wanting a score, a
place, a verdict, and a reader who gives every one of them its full
attention anyway, line by line, without hurrying past the quiet
ones. The thanks is the noticing — thank you for the reading
itself, for slowing down for the small, plain sentences — and the
text then asks for nothing, sitting a while like late light on a
windowsill. It closes on one image meant to keep working after the
last line: a small paper boat still floating on a puddle after the
rain, still afloat because someone folded it with care.

`main.py` writes that text, exactly as written, to
`/output/entry.txt`. It needs no network and nothing varies between
runs, so the judged text is always the same text.

## How it works

Run `python3 main.py` and the script writes the entry text to the
output folder (the `MAKEFUN_OUTPUT_DIR` environment variable, or
`/output` when that is not set), creating the folder if it does not
exist yet.

## Verification

After writing, the script checks that the text is between 1 and
1,000 characters (counted as Unicode code points) and is not only
whitespace. Running it twice produces byte-identical output.
