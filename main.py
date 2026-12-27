import os

LINE = "Kindly wipe your splatters \u2014 the next person's soup deserves a clean stage, not your curry's encore."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
