# 12 percent becomes a jury of twelve.
# The owner is convicted of charger neglect.
# "Sentence" doubles as verdict and this line.
import os

LINE = "I'm not dying at 12%: a jury of twelve convicted you of charger neglect, and my sentence is silence."


def main():
    print(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
