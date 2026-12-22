#!/usr/bin/env python3
"""Run 7: direction marks are not text. norm() drops them, so an Arabic heading is found on a page whose pdftotext
line carries U+202B/U+202C/U+202A around a colon (legivel feature-arabic, 9 Nov). Run: .venv/bin/python tests/test_bidi_marks.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import checks  # noqa: E402

heading = "إشعار للعملاء: كيف تقرأ كشف حساب الطاقة"
page = "‫إشعار للعملاء‪ :‬كيف تقرأ كشف حساب الطاقة‬\n"
assert checks.key_of(heading) in checks.squash(checks.norm(page)), "heading not found once marks are dropped"
assert "‫" not in checks.norm(page) and "‏" not in checks.norm("a‏b")
assert checks.norm("plain text") == "plain text"
# the Arabic tokeniser never let marks into words: unchanged
assert checks.ar_tokens(page) == checks.ar_tokens(heading)
print("ok")
