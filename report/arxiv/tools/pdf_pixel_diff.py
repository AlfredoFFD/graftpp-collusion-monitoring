"""Exact per-page pixel comparison of two PDFs, plus the fonts used on each page.
Usage: py -I pdf_pixel_diff.py <a.pdf> <b.pdf> [dpi]

Each page of both files is rendered at the same dpi (RGB, no alpha). A pixel counts as different when any of its three
channel values differs at all (no tolerance). The script prints the integer count of differing pixels per page, so
rounding cannot hide a mismatch, and says "identical" only when the raw rendered bytes are equal.
"""
import sys

import pymupdf

a_path, b_path = sys.argv[1], sys.argv[2]
dpi = int(sys.argv[3]) if len(sys.argv) > 3 else 100
A, B = pymupdf.open(a_path), pymupdf.open(b_path)
print(f"dpi={dpi}; a pixel differs if any RGB channel differs (no tolerance)")
for i in range(max(len(A), len(B))):
    if i >= len(A) or i >= len(B):
        print(f"page {i + 1}: only in one file")
        continue
    pa = A[i].get_pixmap(dpi=dpi, colorspace=pymupdf.csRGB, alpha=False)
    pb = B[i].get_pixmap(dpi=dpi, colorspace=pymupdf.csRGB, alpha=False)
    if (pa.width, pa.height) != (pb.width, pb.height):
        print(f"page {i + 1}: size differs {pa.width}x{pa.height} vs {pb.width}x{pb.height}")
        continue
    sa, sb = pa.samples, pb.samples
    total = pa.width * pa.height
    if sa == sb:
        diff = 0
    else:
        diff = sum(1 for k in range(0, len(sa), 3) if sa[k:k + 3] != sb[k:k + 3])
    status = "identical" if diff == 0 else "differs"
    fa = sorted({f[3].split("+")[-1] for f in A[i].get_fonts()})
    fb = sorted({f[3].split("+")[-1] for f in B[i].get_fonts()})
    fonts = "same fonts" if fa == fb else f"fonts A={fa} B={fb}"
    print(f"page {i + 1}: {status}, {diff} of {total} pixels differ; {fonts}")
