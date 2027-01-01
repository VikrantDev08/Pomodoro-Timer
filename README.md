# Study Timer

A small Python command-line Pomodoro timer. It runs focus and break sessions, then saves completed sessions as daily totals in `sessions.json`.

## Requirements

- Python 3.8 or newer
- No third-party packages

## Run a timer

From this folder, start the default 25-minute focus session:

```bash
python timer.py focus
```

Start the default 5-minute break:

```bash
python timer.py break
```

Set a custom duration with `--minutes`:

```bash
python timer.py focus --minutes 40
python timer.py break --minutes 10
```

Press **Ctrl+C** to stop a timer early. Only sessions that reach zero are saved.

## View your history

```bash
python timer.py summary
```

The summary lists each date with focus minutes, break minutes, and the number of completed sessions, plus all-time totals. The script creates `sessions.json` next to `timer.py` after the first completed session. You can keep that file to preserve your history or remove it to start fresh.
