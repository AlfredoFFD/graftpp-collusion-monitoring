"""Per-page pixel comparison of two PDFs, plus the fonts used on each page.
Usage: py -I pdf_pixel_diff.py <a.pdf> <b.pdf> [dpi]
For each page: share of pixels that differ (any channel > 32 of 255) and the font names on that page in A and B.
"""
import sys

import pymupdf

a_path, b_path = sys.argv[1], sys.argv[2]
dpi = int(sys.argv[3]) if len(sys.argv) > 3 else 100
A, B = pymupdf.open(a_path), pymupdf.open(b_path)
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
    n = len(sa) // 3
    diff = 0
    for k in range(0, len(sa), 3):
        if (abs(sa[k] - sb[k]) > 32 or abs(sa[k + 1] - sb[k + 1]) > 32 or abs(sa[k + 2] - sb[k + 2]) > 32):
            diff += 1
    fa = sorted({f[3].split("+")[-1] for f in A[i].get_fonts()})
    fb = sorted({f[3].split("+")[-1] for f in B[i].get_fonts()})
    fonts = "same fonts" if fa == fb else f"fonts A={fa} B={fb}"
    imgs = f"images A={len(A[i].get_images())} B={len(B[i].get_images())}"
    print(f"page {i + 1}: {100 * diff / n:.3f}% pixels differ; {imgs}; {fonts}")
