"""One-line tech roast v2: the auth system defeats itself in a loop."""
import os

LINE = "My two-factor auth sent the code to the device that needed the code to receive the code."

def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
