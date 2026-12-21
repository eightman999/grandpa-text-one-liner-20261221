import os

TEXT = "HELLO IT IS GRANDPA. I FOUND THE FLASHLIGHT ON THIS PHONE AT 3AM AND WOKE YOUR GRANDMOTHER. WE ARE BOTH AWAKE NOW. CALL WHEN FREE."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
