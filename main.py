import os

LINE = "My smart fridge updated itself overnight and now won't open until I accept its new terms — the cloud went down and took my leftovers hostage."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
