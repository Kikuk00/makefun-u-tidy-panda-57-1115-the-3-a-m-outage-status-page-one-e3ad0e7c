import os

# Two beats: name the outage and reassure, then the human fixing it.
# Specific time, component and action keep it calm, honest and funny.
ENTRY = "3:07 a.m. outage: checkout is down, your data is safe. Priya is rolling back the bad deploy in her pajamas, tea going cold."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
