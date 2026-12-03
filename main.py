"""
# Entry validated: output is 1-200 chars, one line, deterministic.
Write a one-line office joke to entry.txt in the output directory.
The joke is stored as the JOKE constant and written without a trailing newline.
"""
import os

JOKE = "I treat my expense report like a fiction novel—creative accounting, bestseller potential."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(JOKE)

if __name__ == "__main__":
    main()
