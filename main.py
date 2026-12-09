from pathlib import Path


STORY = "My father taught me to whistle our dog home, then forgot my name. Each Sunday, I whistled outside his nursing-home room. Last week, he whistled back; the dog had been dead forty years."

output_path = Path("/output/entry.txt")
output_path.parent.mkdir(parents=True, exist_ok=True)
output_path.write_text(STORY, encoding="utf-8")
