# Six-axle stopping on heavy-truck descents

**Online Resource 2** · Data and code for *Bounding Emergency Stopping Distance on Heavy-Truck Descents with Brake Fade and Axle-Specific Pressure Deficits*.

## Getting started

The release asset is the complete `ESM_2.zip` archive. For anonymous review, use **Download** to save the entire repository as a ZIP and extract it. In the extracted folder run `python restore.py` (or `python3 restore.py`). This offline command combines the eight text parts, verifies the SHA-256 digest and writes the original `ESM_2.zip`. It requires only Python 3. If you already have the release asset, skip this step.

Unpack `ESM_2.zip` into an empty, writable directory. Keep its folder structure intact. Start with the enclosed `README.txt`.

| Material | Location inside the archive |
| --- | --- |
| Controller benchmark, recorded summaries and selected events | `analysis/` |
| Additional controller comparisons and matched software calculations | `contrasts/` |
| Complete pressure histories and window tests in software | `R8/` |
| Software simulations and step refinement | `software/` |
| Earlier numerical studies and multibody traces | `baseline.zip` |

The benchmark covers 99 controller runs. The additional set includes 16 individual summaries and five groups of four hot resets. The pressure excerpts describe local feedback. The full six-axle pressure checks and parameter sensitivity calculations use software-in-the-loop trajectories.

## Checking the archive

From the extracted directory, use Python 3 with NumPy and pandas to run `python -B check.py` before regenerating results. See `README.txt` for rebuild commands and compiler requirements. These commands run offline. Regenerating the multibody runs requires a separate licensed TruckSim installation and database.

**ESM_2.zip** · 33,127,469 bytes

SHA-256

```text
9f43876a6608c871b06689833741e4ced58d7f11e877f1a0a2de6d04f144e652
```

