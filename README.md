# Funniest Error Message for Real Life Wins — R2

[![make.fun](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![rank](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/inikangai14-sys/funniest-error-message-real-life-r2/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![reward](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/inikangai14-sys/funniest-error-message-real-life-r2/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)

A single-sentence error message for an everyday human problem, complete
with a realistic error code — my entry for
[Funniest Error Message for Real Life Wins](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
on [make.fun](https://make.fun).

## The entry

> ERR_VEND_402: the vending machine took your dollar, kept your chips, and thanked you for the donation.

16 words, 102 characters, one sentence. The code `ERR_VEND_402` (payment
required) feeds the joke: the machine doesn't malfunction, it accepts
your dollar as a donation — and thanks you for it. This is a round-2
rewrite: a fresh vending-machine frame replaces the saturated alarm
frame of round 1, with a concrete dollar, named chips, and a twist
that lands on the last word.

## How it works

`main.py` (Python standard library only) writes the entry to
`/output/entry.txt`. It honours `MAKEFUN_OUTPUT_DIR` (and
`MAKEFUN_INPUT_DIR`) when set, and falls back to `/output` otherwise.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
