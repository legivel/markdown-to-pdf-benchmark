"""Unit test for the printed-syntax gate (run 7, the audit of run 6: the code-block exclusion was never exercised).
Run: bench/.venv/bin/python bench/tests/test_syntax_leak.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from checks import syntax_leaks  # noqa: E402

SRC = """# Title

Text with a note.[^1] Inline code `[^x]` and `[ ]` stays.

- [ ] open task
- [x] done task

```markdown
Fenced: [^2] and ::: and - [ ] inside code
```

::: {lang=ar}
Arabic
:::

[^1]: The note.
"""
# A correct rendering prints the markers that sit inside code, and none of the others.
good = "Title\nText with a note.1 Inline code [^x] and [ ] stays.\nopen task\ndone task\nFenced: [^2] and ::: and - [ ] inside code\nArabic\n1 The note."
bad = good + "\n[^1] [ ] open task [x] done task ::: {lang=ar} :::"
assert syntax_leaks(SRC, good) == {"footnote": 0, "fenced_div": 0, "task_list": 0}, syntax_leaks(SRC, good)
assert syntax_leaks(SRC, bad) == {"footnote": 1, "fenced_div": 2, "task_list": 2}, syntax_leaks(SRC, bad)
assert syntax_leaks("# Plain\n\nNo markers, `[^x]` only in code.\n", "anything [^x]") is None
print("ok")
