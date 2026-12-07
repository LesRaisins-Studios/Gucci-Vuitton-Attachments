"""Restore the pack's slot icon badges. Run with Python 3 and Pillow installed."""

from pathlib import Path
from struct import pack
from tempfile import NamedTemporaryFile

from PIL import Image, PngImagePlugin


SLOT_DIR = (
    Path(__file__).resolve().parents[1]
    / "common/src/main/resources/assets/guccivuitton/custom/gucci_vuitton_attachment"
    / "assets/gucci_attachments/textures/attachment/slot"
)
BADGE = SLOT_DIR / "a_pattern.png"


def save_icon(image, path, info):
    # Pillow reads these PNG color chunks but needs them explicitly on save.
    chunks = PngImagePlugin.PngInfo()
    if "gamma" in info:
        chunks.add(b"gAMA", pack(">I", round(info["gamma"] * 100000)))
    if "chromaticity" in info:
        values = [round(value * 100000) for value in info["chromaticity"]]
        chunks.add(b"cHRM", pack(">8I", *values))
    if "srgb" in info:
        chunks.add(b"sRGB", bytes([info["srgb"]]))

    options = {key: info[key] for key in ("icc_profile", "dpi") if key in info}
    with NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        temporary = Path(stream.name)
    try:
        image.save(temporary, format="PNG", pnginfo=chunks, **options)
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def main():
    with Image.open(BADGE) as source:
        badge = source.convert("RGBA")

    updated = already_badged = 0
    for path in sorted(SLOT_DIR.glob("*.png")):
        if path == BADGE:
            continue
        with Image.open(path) as source:
            if source.size != badge.size:
                raise ValueError(f"{path.name} has size {source.size}, expected {badge.size}")
            icon = source.convert("RGBA")
            info = source.info.copy()
        result = Image.alpha_composite(icon, badge)
        if result.tobytes() == icon.tobytes():
            already_badged += 1
            continue
        save_icon(result, path, info)
        updated += 1
    print(f"Updated {updated} slot icons. {already_badged} already had the badge.")


if __name__ == "__main__":
    main()
