"""Write one image that sums up the world news of Friday 4 December 2026."""
import os
import shutil

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(OUT, exist_ok=True)
target = os.path.join(OUT, "entry.png")
shutil.copyfile("entry.png", target)

size = os.path.getsize(target)
if size < 1 or size > 1_048_576:
    raise SystemExit(f"entry.png is {size} bytes; the limit is 1 MiB")
print(f"wrote {target} ({size} bytes)")
