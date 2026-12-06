# JSON Diff Lite

Compare two JSON files recursively and print each changed path with its old and new values. No dependencies; useful for config reviews and small scripts.

## Usage

```bash
python main.py before.json after.json
```

Exit status is `0` when the documents match, `1` when they differ, and `2` for invalid input. Paths use JSON Pointer escaping.

Requires Python 3.9+. Licensed under MIT.
