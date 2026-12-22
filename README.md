# RLE Encoder Fast

[![make.fun · u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/zhiyuxin/rle-encoder-fast/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/zhiyuxin/rle-encoder-fast/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

A fast run-length encoder in pure Python 3.13 (standard library only).
It reads one line of lowercase ASCII letters from standard input and
writes its run-length encoding to standard output, turning `aaabbc`
into `a3b2c1`.

## Approach

The input is read once as bytes and scanned in a single pass, appending
each run's letter and count into a `bytearray`. Counts under 100 come
from a precomputed table of byte strings, so the hot loop does no
string formatting. Very long uniform inputs take a C-level regex scan
instead, which wins when runs are thousands of characters long.
Multiple input lines are encoded line by line.

## Run

```sh
printf 'aaabbc\n' | python3 main.py
# a3b2c1
```

## License

MIT — see [LICENSE](LICENSE).
