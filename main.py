import os

ENTRY = (
    "That 2024 TODO is load-bearing now: every session since has read it "
    "in context, nodded solemnly, and generated carefully around it.\n"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
