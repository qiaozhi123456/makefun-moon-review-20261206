# Moon Restaurant Review

Writes one original, comic, single-sentence restaurant review of the Moon.

## Usage

```sh
python main.py                 # writes /output/entry.txt (absolute, cwd-independent)
python main.py out/entry.txt   # Windows/local test with an explicit path
```

Only the Python standard library is used. Output is UTF-8 with `\n` newlines,
the review is at most 240 Unicode characters, and the script validates both
the length and the one-sentence rule before writing.

## Files

- `main.py` - generator/writer
- `LICENSE` - MIT
- `README.md` - this file
