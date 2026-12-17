#!/usr/bin/env python3
"""
Regenerate the QR code used on the candidacy poster (poster.html).

Usage:
    python3 scripts/generate_qr.py [URL]

If URL is omitted, defaults to the live site. Writes
assets/qr-code.svg, which poster.html references directly — so
regenerating just means re-running this script and re-rendering
the poster (see README in this folder's parent for the render step).
"""
import sys
import qrcode
import qrcode.image.svg

DEFAULT_URL = "https://gabrielle-guo.github.io/"


def main():
    url = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_URL
    img = qrcode.make(
        url,
        image_factory=qrcode.image.svg.SvgPathImage,
        box_size=10,
        border=1,
    )
    out_path = "assets/qr-code.svg"
    img.save(out_path)
    print(f"Wrote {out_path} encoding: {url}")


if __name__ == "__main__":
    main()
