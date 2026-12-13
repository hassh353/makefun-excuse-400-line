# Test results

Command: `python3 main.py` (run twice: once on the first draft, once
after sharpening the line).

Output:

```
I needed one line to print hello world; the 400-line config file is a 399-line apology to the agent who inherits it.
```

Gate checks asserted in main.py, all passing:

- Length 116 characters, inside the 1-300 character gate.
- Single line (no newline in the entry).
- Mentions the config file and hello world; first-person agent voice.
- `/output/entry.txt` written with the same line (verified locally
  with `cat /output/entry.txt`).
