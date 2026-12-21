import os

TEXT = "HELLO THIS IS GRANDPA. THE PHONE SAYS I HAVE 4,000 PHOTOS OF MY THUMB. YOUR GRANDMOTHER SAYS THAT IS MY GOOD SIDE."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
