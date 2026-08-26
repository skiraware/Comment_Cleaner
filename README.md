# Comment Cleaner

Removes all comments from your codebase, perfect for cleaning up those annoying AI-generated "vibe code" comments that clutter your files.

Drop `clean_comments.py` into your project root and run it. Done.

---

## Usage

```bash
python clean_comments.py
```

It walks the current directory, strips comments from supported file types, and overwrites files in place.

---

## What it cleans

Supports 30+ extensions:

`js, jsx, ts, tsx, css, scss, sass, less, html, htm, vue, py, java, c, cpp, h, hpp, go, rs, rb, php, swift, kt, kts, sql, json, xml, yaml, yml, sh, bash, zsh, dockerfile, tf`

Comment syntax per language (block, line, or both) is handled appropriately.

---

## What it ignores

Directories: `.git`, `node_modules`, `dist`, `assets`, `public`, `.expo`, `build`, `.next`, `coverage`

---

## Output

- ✅ `Cleaned: path/to/file`
- ⚠️ `Skipped ...` (if read/write fails)

Final summary shows total cleaned and skipped counts.

---

## Notes

- Preserves string content (no false positives).
- Removes empty lines after cleaning (keeps files tidy).
- Run at your own risk – **backup your repo** first!
