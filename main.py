import os

LINE = "★☆☆☆☆ I'm the only one losing weight, and I get sat on for it: January language app, February gym, 3:12 a.m. $47 garlic press — he's monolingual, unfit, still buying pre-minced."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
