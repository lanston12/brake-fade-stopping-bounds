"""Restore Online Resource 2 from its portable text parts. Python 3, standard library."""
import base64
import hashlib
from pathlib import Path

folder = Path(__file__).resolve().parent
expected = "9f43876a6608c871b06689833741e4ced58d7f11e877f1a0a2de6d04f144e652"
data = b"".join(base64.b64decode((folder / ("ESM_2.%02d.txt" % i)).read_bytes())
                for i in range(1, 9))
if len(data) != 33127469 or hashlib.sha256(data).hexdigest() != expected:
    raise SystemExit("Checksum mismatch. Download all eight parts again.")
target = folder / "ESM_2.zip"
if target.exists() and target.read_bytes() != data:
    raise SystemExit("A different ESM_2.zip already exists. Please use an empty folder.")
if not target.exists():
    with target.open("xb") as stream:
        stream.write(data)
print("SHA-256 verified. Extract", target)
