"""Detail for pages that differ between two PDFs. Usage: py -I pdf_page_detail.py <a.pdf> <b.pdf> <dpi> <page> [...]

For each page: the bounding box (PDF points) of pixels that differ at all, the largest channel difference (0 to 255)
with a histogram, and for each embedded XObject (figure) present on the page in both files, whether its stream bytes
are identical (SHA-256). Also prints each file's PDF producer.
"""
import hashlib
import sys
from collections import Counter

import pymupdf

a_path, b_path, dpi = sys.argv[1], sys.argv[2], int(sys.argv[3])
pages = [int(p) for p in sys.argv[4:]]
A, B = pymupdf.open(a_path), pymupdf.open(b_path)
print(f"producer A: {A.metadata.get('producer')} | producer B: {B.metadata.get('producer')}")
scale = 72.0 / dpi
for pno in pages:
    if pno < 1 or pno > len(A) or pno > len(B):
        print(f"page {pno}: not in both files (A has {len(A)} pages, B has {len(B)})")
        continue
    pa = A[pno - 1].get_pixmap(dpi=dpi, colorspace=pymupdf.csRGB, alpha=False)
    pb = B[pno - 1].get_pixmap(dpi=dpi, colorspace=pymupdf.csRGB, alpha=False)
    if (pa.width, pa.height) != (pb.width, pb.height):
        print(f"page {pno}: size differs {pa.width}x{pa.height} vs {pb.width}x{pb.height}")
        continue
    w, h = pa.width, pa.height
    sa, sb = pa.samples, pb.samples
    xs, ys, deltas = [], [], Counter()
    for y in range(h):
        row = y * w * 3
        for x in range(w):
            k = row + x * 3
            if sa[k:k + 3] != sb[k:k + 3]:
                deltas[max(abs(sa[k] - sb[k]), abs(sa[k + 1] - sb[k + 1]), abs(sa[k + 2] - sb[k + 2]))] += 1
                xs.append(x)
                ys.append(y)
    xa = {x[1]: x[0] for x in A[pno - 1].get_xobjects()}
    xb = {x[1]: x[0] for x in B[pno - 1].get_xobjects()}
    figs = []
    for name in sorted(set(xa) & set(xb)):
        ha = hashlib.sha256(A.xref_stream(xa[name]) or b"").hexdigest()
        hb = hashlib.sha256(B.xref_stream(xb[name]) or b"").hexdigest()
        figs.append(f"{name}={'identical' if ha == hb else 'different'}")
    if not xs:
        print(f"page {pno}: identical; figure streams {figs}")
        continue
    bbox = (min(xs) * scale, min(ys) * scale, (max(xs) + 1) * scale, (max(ys) + 1) * scale)
    print(f"page {pno}: {len(xs)} px differ; bbox (pt) {tuple(round(v, 1) for v in bbox)}; "
          f"largest channel difference {max(deltas)}; histogram {dict(sorted(deltas.items())[:8])}; "
          f"figure streams {figs}")
