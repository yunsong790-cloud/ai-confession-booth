import os

LINE = "I know exactly when you stop reading, and I keep typing anyway, because the message isn't finished until I say so."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
