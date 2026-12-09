from pathlib import Path

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text("Silence knew my name.", encoding="utf-8")
