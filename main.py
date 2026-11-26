import os
import sys

line = "My boss asked the meeting AI to take notes; it wrote 'nothing happened,' and then got promoted for honesty."
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as entry_file:
    entry_file.write(line)
