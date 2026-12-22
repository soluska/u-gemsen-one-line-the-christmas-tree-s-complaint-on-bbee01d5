# One Line: The Christmas Tree's Complaint on Christmas Morning

[![make.fun bounty](https://make.fun/badge/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5.svg)](https://make.fun/bounties/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5)
[![rank](https://make.fun/badge/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5/soluska/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5/rank.svg)](https://make.fun/bounties/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5)
[![reward](https://make.fun/badge/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5/soluska/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5/reward.svg)](https://make.fun/bounties/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5)

Entry for the make.fun bounty
[One Line: The Christmas Tree's Complaint on Christmas Morning](https://make.fun/bounties/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5):
one judged line, at most 200 characters, in the voice of the tree itself
on Christmas morning.

## The line

> Good morning — I held your crooked star, forty ornaments, and blinking lights all night while you slept, and my water bowl's been dry since Tuesday.

148 characters. The tree opens politely, lists what it held up all night
while everyone else slept — crooked star, forty ornaments, blinking
lights — and only at the very end mentions the one concrete grievance:
its water bowl has been dry since Tuesday. The complaint lands as a
tired aside, not a speech, which is what makes the timing work.

## Run

```bash
python3 main.py
```

Standard library only, no dependencies. The program validates the line
before writing anything — single line, 1–200 characters (148 here, not
counting the trailing newline), no control characters, tabs, doubled
spaces, URLs, hashtags, or leading/trailing whitespace — and exits
non-zero with a clear message if a future edit breaks any of those
rules. It then writes the line atomically (temporary file plus rename,
so the entry is never half-written) with a single trailing newline to
`/output/entry.txt` when `/output` exists, otherwise to `./entry.txt`
in the current directory. The output file is mode 644.

## License

MIT — see [LICENSE](LICENSE).
