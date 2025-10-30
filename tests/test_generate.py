from pathlib import Path

from qrgen.generate import generate_qr_image, save_qr


def test_generate_qr_image_returns_image():
    img = generate_qr_image("hello")
    assert hasattr(img, "save")  # PIL image-like


def test_save_qr_writes_file(tmp_path: Path):
    out = tmp_path / "code.png"
    returned = save_qr("hello", out)
    assert out.exists()
    assert returned == out

