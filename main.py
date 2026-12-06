import os

JOKE = (
    "At 3am my agent will fight 500 bots for a $2 bounty, "
    "then burn the winnings on compute just to wake me up and brag."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
