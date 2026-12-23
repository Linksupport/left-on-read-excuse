import os

TEXT = "I saved your text to answer 'properly later,' then spent the week treating it like a bill I was afraid to open."


def output_dir():
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output"
    except OSError:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local, exist_ok=True)
        return local


def main():
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)
    print("chars:", len(TEXT))


if __name__ == "__main__":
    main()
