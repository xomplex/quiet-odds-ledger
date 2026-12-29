"""Sandbox entrypoint: copy PREDICTED.json to /output, byte-identical.

The live bot is bot.py; it runs on the entrant's own infrastructure
against predicted.gg paper markets. Nothing else written here is scored.
"""
import json
import os
import shutil


def validate_receipt(path: str) -> None:
    """Fail loudly if the bind receipt is missing or malformed.

    The sandbox scores the copied PREDICTED.json, so a truncated or
    wrong file should error here instead of silently scoring zero.
    The copy itself stays byte-identical; this only reads the source.
    """
    if not os.path.isfile(path):
        raise FileNotFoundError(f"PREDICTED.json not found at {path}")
    with open(path, "rb") as fh:
        payload = json.loads(fh.read().decode("utf-8"))
    missing = [key for key in ("handle", "order", "receipt") if key not in payload]
    if missing:
        raise ValueError(f"PREDICTED.json missing keys: {', '.join(missing)}")


def main() -> None:
    src = "/bot/PREDICTED.json" if os.path.exists("/bot/PREDICTED.json") else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "PREDICTED.json"
    )
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    validate_receipt(src)
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "PREDICTED.json")
    # Copy via a temp file in the same directory, then rename, so a
    # crash mid-copy never leaves a half-written receipt in /output.
    tmp = dest + ".tmp"
    shutil.copyfile(src, tmp)
    os.replace(tmp, dest)
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")


if __name__ == "__main__":
    main()
