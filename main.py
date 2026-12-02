"""Last Words at One Percent — writes the entry line to /output/entry.txt."""
import os

ENTRY_TEXT = "For the record: you had 47% when you opened TikTok. I did not 'die suddenly.'"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)

if __name__ == "__main__":
    main()
