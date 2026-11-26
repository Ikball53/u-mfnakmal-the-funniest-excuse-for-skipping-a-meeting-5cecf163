# The Funniest Excuse for Skipping a Meeting

One-line entry for the make.fun competition
`u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163`.

## The line

> I spent the whole meeting on hold with IT about why I couldn't join the meeting.

80 characters, one line, no trailing newline. A deadpan excuse for
skipping a pointless Zoom call: one concrete detail (on hold with IT),
with the twist landing in the last words — missing the meeting because
you were busy trying to join it.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Writes exactly the line above to `<output dir>/entry.txt`, creating
the directory if needed. Python 3.13, standard library only.
