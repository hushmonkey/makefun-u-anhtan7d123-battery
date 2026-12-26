import os

EXCUSE = "Battery at 12%: I'm not dying, I'm just low on juice and need a 12% power nap."


def main():
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
