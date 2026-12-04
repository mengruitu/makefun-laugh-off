from pathlib import Path

LINE = "I asked for a moment of silence at work and my manager asked if we could do it asynchronously."

# Keep the entry to one short line that can be read in a breath.
if len(LINE) > 120:
    raise ValueError("LINE must fit in one breath")

if __name__ == "__main__":
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(LINE.encode("utf-8"))
