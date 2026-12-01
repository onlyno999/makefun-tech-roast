import os

ENTRY = "I asked the AI to roast my code. It printed my commit history and said, 'No further comment needed.'"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(ENTRY.strip() + "\n")
