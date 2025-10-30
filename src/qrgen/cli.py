from __future__ import annotations

import argparse
from pathlib import Path

from .generate import save_qr


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Generate QR codes from text or URLs")
    parser.add_argument("data", help="Text or URL to encode as a QR code")
    parser.add_argument("-o", "--output", default="qr.png", help="Output image path (default: qr.png)")
    parser.add_argument("--box-size", type=int, default=10, help="Size of each QR box (default: 10)")
    parser.add_argument("--border", type=int, default=4, help="Border width in boxes (default: 4)")
    parser.add_argument(
        "--error-correction",
        choices=["L", "M", "Q", "H"],
        default="M",
        help="Error correction level (default: M)",
    )
    parser.add_argument("--fill-color", default="black", help="QR color (default: black)")
    parser.add_argument("--back-color", default="white", help="Background color (default: white)")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    out_path = save_qr(
        args.data,
        args.output,
        box_size=args.box_size,
        border=args.border,
        error_correction=args.error_correction,
        fill_color=args.fill_color,
        back_color=args.back_color,
    )
    print(f"Saved QR to {Path(out_path).resolve()}")


if __name__ == "__main__":  # pragma: no cover
    main()

