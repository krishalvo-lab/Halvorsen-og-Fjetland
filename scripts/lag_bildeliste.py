"""Lager bilder.json: bildene til hver maskin, i rekkefølge.

Hovedbildet er bilder/<maskin>.jpg. Ekstra bilder legges i mappa bilder/<maskin>/
(f.eks. bilder/vtw18/), og vises sortert på filnavn (01.jpg, 02.jpg …).

Bilder i maskinmappene gjøres klare for nett: snus riktig, skaleres ned til
maks 1600 px, lagres som JPEG og får fjernet EXIF (GPS-posisjon, telefonmodell).
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageOps

try:
    from pillow_heif import register_heif_opener  # bilder fra iPhone (.heic)
    register_heif_opener()
except ImportError:
    pass

sys.path.insert(0, str(Path(__file__).parent))
from sync_bookinger import MASKINER  # noqa: E402

ROT = Path("bilder")
MAKS = 1600
TYPER = {".jpg", ".jpeg", ".png", ".webp", ".heic", ".heif"}


def klargjor(fil: Path) -> Path:
    """Gjør bildet nettklart. Returnerer stien til den ferdige JPEG-en."""
    with Image.open(fil) as im:
        har_exif = bool(im.getexif()) or "exif" in im.info
        stor = max(im.size) > MAKS
        er_jpeg = fil.suffix.lower() == ".jpg" and im.format == "JPEG"
        if er_jpeg and not stor and not har_exif:
            return fil
        im = ImageOps.exif_transpose(im).convert("RGB")
        im.thumbnail((MAKS, MAKS), Image.LANCZOS)
        ny = fil.with_suffix(".jpg")
        im.save(ny, "JPEG", quality=82, optimize=True, progressive=True)
    if ny != fil:
        fil.unlink()
    print(f"Klargjort: {ny}")
    return ny


def main() -> int:
    data: dict[str, list[str]] = {}
    for mid, _ in MASKINER:
        liste = []
        if (ROT / f"{mid}.jpg").exists():
            liste.append(f"bilder/{mid}.jpg")
        mappe = ROT / mid
        if mappe.is_dir():
            filer = sorted(f for f in mappe.iterdir() if f.suffix.lower() in TYPER)
            for f in filer:
                try:
                    liste.append(klargjor(f).as_posix())
                except Exception as e:  # ødelagt fil skal ikke stoppe resten
                    print(f"Hopper over {f}: {e}")
        data[mid] = sorted(set(liste), key=liste.index)
    with open("bilder.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("Bilder:", {k: len(v) for k, v in data.items()})
    return 0


if __name__ == "__main__":
    sys.exit(main())
