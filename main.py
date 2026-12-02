import os

LINE = "Vampire, dawn ends your shift mid-hunt: this sunscreen buys the walk home past sunrise — no ash, no sprint, just overtime the sun can't cancel."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
