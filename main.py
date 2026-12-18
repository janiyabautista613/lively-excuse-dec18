import os

ENTRY = (
    "Running late? ExcuseMe writes your perfect alibi in one tap: a fresh, boss-proof "
    "excuse for work, ready before your manager even asks. Choose your chaos (dead "
    "alarm, rogue bus, hostage-taking goldfish), dial the tone from believable to "
    "absurd, and get lines like 'My alarm quit, my bus eloped, and Kevin the "
    "goldfish has my shoe.' It remembers each excuse you have used, so you never "
    "repeat one, and schedules the text for a believable minute. Download ExcuseMe "
    "free: be late, but be legendary."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
