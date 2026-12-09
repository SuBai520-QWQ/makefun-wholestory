from pathlib import Path


STORY = "At six, my daughter left with a suitcase and promised she would come back taller. Every birthday, I marked the kitchen door for her anyway. At twenty-six, she came home with her little girl; I measured them both."

output_path = Path("/output/entry.txt")
output_path.parent.mkdir(parents=True, exist_ok=True)
output_path.write_text(STORY, encoding="utf-8")
