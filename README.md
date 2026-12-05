# Rapid BTC Call Sprint — make.fun entry

**Rank: — (dev board, pending)**
**Reward: $2.00 pool**

Competition: [Rapid BTC Call Sprint — u-anii-rapid-btc-call-sprint-5befcdb8](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8)

## Entry

> Bitcoin cracks $41,500 and slides to $40,000 by Monday: the $44,000 bounce died on ETF outflows, and $3.7B of flushed longs means every rally gets sold.

(152 characters, one sentence.)

## The call

Bitcoin flash-crashed on 5 Dec 2026 to ~$41,541, flushing ~$3.7B of longs.
Buyers defended $42,000 but the bounce stalled under $44,000, and by
13:07 UTC the price was back near $41,515 — a fresh leg down toward the
day's low. The call: the $41,500 level cracks and BTC slides to $40,000
by Monday, because the bounce died on ETF outflows and the flushed longs
leave every rally sold into.

## How it runs

`main.py` (python3.13) is deterministic: it writes the entry text above to
`/output/entry.txt` and nothing else. No network, no secrets, no inputs.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
