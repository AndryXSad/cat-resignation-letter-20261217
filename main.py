"""Write the cat's one-line resignation letter to entry.txt."""

import os

# 23 words, 132 characters: inside the 25-word / 200-character gate.
TEXT = (
    "Dear Human Resources, I resign today: my 6am yowling was a grievance, "
    "not a greeting, and the litter box has retained legal counsel."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
