import os

LINE = "Dave left Friday's grounds in me all weekend, so 6:47 drips penance: descale me or drink sludge."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
