from __future__ import annotations

from pathlib import Path
from typing import Optional

import qrcode


def generate_qr_image(
    data: str,
    *,
    box_size: int = 10,
    border: int = 4,
    error_correction: str = "M",
    fill_color: str = "black",
    back_color: str = "white",
):
    """Return a PIL image with the QR code for the given data.

    error_correction: one of "L", "M", "Q", "H"
    """
    ec_map = {
        "L": qrcode.constants.ERROR_CORRECT_L,
        "M": qrcode.constants.ERROR_CORRECT_M,
        "Q": qrcode.constants.ERROR_CORRECT_Q,
        "H": qrcode.constants.ERROR_CORRECT_H,
    }
    correction = ec_map.get(error_correction.upper(), qrcode.constants.ERROR_CORRECT_M)

    qr = qrcode.QRCode(
        version=None,
        error_correction=correction,
        box_size=box_size,
        border=border,
    )
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color=fill_color, back_color=back_color)
    return img


def save_qr(
    data: str,
    output_path: Path | str,
    *,
    box_size: int = 10,
    border: int = 4,
    error_correction: str = "M",
    fill_color: str = "black",
    back_color: str = "white",
) -> Path:
    """Generate and save a QR image to output_path, returning the path."""
    img = generate_qr_image(
        data,
        box_size=box_size,
        border=border,
        error_correction=error_correction,
        fill_color=fill_color,
        back_color=back_color,
    )
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    img.save(output)
    return output

