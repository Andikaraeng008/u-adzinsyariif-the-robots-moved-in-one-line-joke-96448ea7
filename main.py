import os

TEXT = "The fridge ordered oat milk, judged my cheese, and started calling itself head of household."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as out:
    out.write(TEXT)
