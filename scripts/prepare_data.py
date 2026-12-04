"""Extract the project's prepared CSV; no modeling or external packages required."""
from pathlib import Path
import gzip, hashlib, json, shutil

root = Path(__file__).resolve().parents[1]
manifest = json.loads((root / "data/input_manifest.json").read_text(encoding="utf-8"))
target = root / "data" / manifest["extracted_filename"]
expected = manifest["sha256"]

def checksum(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

if target.exists():
    if checksum(target) != expected:
        raise SystemExit("An existing CSV differs from the project input. Move it aside before extracting.")
    print("The existing CSV matches the project input.")
else:
    temporary = target.with_suffix(".csv.extracting")
    try:
        with gzip.open(root / "data/hotel_bookings_cleaned.csv.gz", "rb") as source, temporary.open("xb") as destination:
            shutil.copyfileobj(source, destination)
        if checksum(temporary) != expected:
            raise SystemExit("Checksum failed; the extracted file was not published.")
        temporary.replace(target)
    finally:
        if temporary.exists():
            temporary.unlink()
    print("Extracted and verified:", target)
