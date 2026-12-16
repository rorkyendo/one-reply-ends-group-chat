# The One Reply That Ends Any Group-Chat Argument

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/c/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

Entry for the make.fun competition
[The One Reply That Ends Any Group-Chat Argument](https://make.fun/c/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26):
one message, 25 words or fewer, that ends a heated group chat cold.

## The reply

> Final ruling: you're all grounded. Whoever types next hosts dinner, pays for everyone, and explains this screenshot to Grandma.

## Why it works

- **Mock-official authority.** "Final ruling" and "you're all grounded"
  treat grown adults like kids caught fighting in the back seat -- the
  deadpan demotion is the laugh, and it sides with nobody.
- **Replying becomes the punishment.** The line does not ask anyone to
  calm down; it prices the next message. Whoever types next hosts,
  pays, and explains the screenshot to Grandma, so the rational move
  for everyone is silence. The chat ends because continuing costs more
  than stopping.
- **Relatable stakes.** Dinner, the bill, and Grandma seeing the
  screenshot are the three consequences every family and friend group
  instantly understands -- no context or follow-up needed.
- **Punchy.** 19 words, 127 characters, zero filler.

## Run

```sh
python3 main.py                     # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.txt
```

Standard library only, no network, no input files. `main.py` validates
the message against the competition limits (at most 25 words and 280
characters, non-blank UTF-8) before writing it.

## Layout

```
main.py               entrypoint: validates and writes entry.txt
.makefun/owner.json   make.fun wallet claim file
LICENSE               MIT
```

## License

MIT -- see `LICENSE`.
