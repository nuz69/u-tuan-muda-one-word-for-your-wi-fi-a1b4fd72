"""
Winning entry 'Gaslit' captures the psychological torment of four full signal bars
while web pages mysteriously time out, making reality itself feel like it's buffering.
"""

import os

def main():
    word = "Gaslit"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(word)

if __name__ == "__main__":
    main()
