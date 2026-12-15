import os

ENTRY = (
    "My kid's school called at 8:56 about a missing shoe; "
    "by 9:10 I had 3 left shoes and no answers."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
