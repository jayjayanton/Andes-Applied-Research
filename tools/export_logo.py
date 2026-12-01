"""Export social and presentation artwork from the website's vector identity."""
from io import BytesIO
from pathlib import Path

import pymupdf
from PIL import Image

IMAGES = Path(__file__).resolve().parents[1] / "images"

def on_background(source, size, max_art_size, background):
    with pymupdf.open(IMAGES / source) as svg:
        page = svg[0]
        scale = min(max_art_size[0] / page.rect.width, max_art_size[1] / page.rect.height)
        pixmap = page.get_pixmap(matrix=pymupdf.Matrix(scale, scale), alpha=True)
        artwork = Image.open(BytesIO(pixmap.tobytes("png"))).convert("RGBA")
    canvas = Image.new("RGB", size, background)
    offset = ((size[0] - artwork.width) // 2, (size[1] - artwork.height) // 2)
    canvas.paste(artwork, offset, artwork)
    return canvas

if __name__ == "__main__":
    on_background("meridian-logo-light.svg", (1200, 630), (840, 330), "#142943").save(IMAGES / "meridian-social.png", optimize=True)
    on_background("meridian-logo.svg", (1600, 540), (1480, 450), "white").save(IMAGES / "meridian-presentation.png", optimize=True)
    on_background("meridian-mark.svg", (800, 800), (640, 640), "white").save(IMAGES / "meridian-profile.png", optimize=True)
