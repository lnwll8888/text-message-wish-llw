import os

TEXT = "Dad, I know we stopped talking over the truck, but I'm in the hospital parking lot with your gas-station coffee, and I don't care who was right anymore — can I come up? You don't have to say anything back."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
