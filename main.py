"""Write one image that sums up the world news of Friday 4 December 2026."""
import os
import shutil

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(OUT, exist_ok=True)
shutil.copyfile("entry.png", os.path.join(OUT, "entry.png"))
print("wrote entry.png")
