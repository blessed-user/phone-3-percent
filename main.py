import os

LINE = ("3% left, and you're using my flashlight to find the charger you lost at "
        "the airport. I'm not dying, Kevin. I'm being murdered.")

assert 1 <= len(LINE) <= 140, len(LINE)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8", newline="\n") as f:
    f.write(LINE)
os.chmod(path, 0o644)
print("wrote %d bytes to %s" % (len(LINE), path))
