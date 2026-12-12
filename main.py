import os

TEXT = "Every lunch your neighbour's microwave reheats one burrito and eats my entire signal, and it doesn't even pay rent."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
