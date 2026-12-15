# Awake and Emotionally Involved

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/androyesfernandez/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/androyesfernandez/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)

## What it does

`main.py` is a small validated entry writer. It embeds one line, checks it
against the gate rules (1-140 characters, ends with a period, single line,
no leading/trailing whitespace or control characters, UTF-8 encodable), and
then writes it to `/output/entry.txt`, creating `/output` if possible. If
`/output` is not writable, it falls back to `./entry.txt` in the current
working directory.

## The line

> At 3:12 you told the fridge 'we need to talk,' so yes, I'm awake and emotionally involved now.

That is 94 characters.

## How to run

```bash
python3 main.py
```

It prints a short confirmation with the character count and the path written.

## Output format

The output file is UTF-8, contains exactly the line above, and has no
trailing newline.
