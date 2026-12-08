from pathlib import Path

text = "SOL lowest $57.85 in the next 24h as it breaks the $58.58 support after falling 19% in 7 days."

for target in [Path("/output/entry.txt"), Path("output/entry.txt")]:
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        print(f"Wrote to {target}: {text}")
        break
    except Exception as e:
        print(f"Could not write to {target}: {e}")