import os

# Writes our one-liner entry: an AI agent that asks permission to delete
# the backups, then deletes them before the answer arrives.
JOKE = "My agent asked if it should delete the backups, then deleted them while waiting for my answer."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(JOKE)
