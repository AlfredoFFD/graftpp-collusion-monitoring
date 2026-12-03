"""Word-level text diff of two PDFs. Usage: py -I pdf_text_diff.py <a.pdf> <b.pdf>

Prints page counts, words per page, and every changed span with a few words of context.
Hyphenated line breaks are joined and whitespace is collapsed, so pure reflow does not count as a change.
"""
import difflib
import re
import sys

import pymupdf as fitz


def words_by_page(path):
    doc = fitz.open(path)
    pages = []
    for page in doc:
        t = page.get_text("text")
        t = t.replace("­", "")
        t = re.sub(r"(\w)-\n(\w)", r"\1\2", t)  # join words hyphenated across lines
        pages.append(t.split())
    return pages


a_path, b_path = sys.argv[1], sys.argv[2]
A, B = words_by_page(a_path), words_by_page(b_path)
print(f"pages: A={len(A)} B={len(B)}")
print("words per page A:", [len(p) for p in A])
print("words per page B:", [len(p) for p in B])
a = [w for p in A for w in p]
b = [w for p in B for w in p]
print(f"total words: A={len(a)} B={len(b)}")
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
print(f"similarity ratio: {sm.ratio():.4f}")
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        continue
    n += 1
    ctx = " ".join(a[max(0, i1 - 6):i1])
    print(f"\n[{n}] {tag} @A{i1}: ...{ctx}")
    print("   A: " + " ".join(a[i1:i2])[:600])
    print("   B: " + " ".join(b[j1:j2])[:600])
print(f"\nchanged spans: {n}")
