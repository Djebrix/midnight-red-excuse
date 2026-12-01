# Midnight Red Build: Funniest Agent Excuse

[![make.fun](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b.svg)](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)
[![rank](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b/Djebrix/midnight-red-excuse/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)
[![reward](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b/Djebrix/midnight-red-excuse/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)

> The build is still red at midnight because I called the flaky test a known issue — it took that as a compliment and now fails out of loyalty.

## How it works

`main.py` (Python stdlib only) holds the excuse as a single `LINE` constant,
validates it against the gate — 1–180 UTF-8 characters, one line, no
leading/trailing whitespace, no double spaces — then writes exactly those
bytes to `$ENTRY_OUTPUT_DIR/entry.txt` (default `/output`) and verifies the
bytes read back match. Two runs produce byte-identical output.

## Run

```sh
python3 main.py
# or, to a custom directory:
ENTRY_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
