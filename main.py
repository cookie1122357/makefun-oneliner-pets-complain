import os

# One-line entry: a cat complaining about its human (max 140 chars per kit).
LINE = "You bought me a $200 bed. I sleep in the box it came in. Your taste is the real tragedy here."

def main():
    text = LINE.strip()
    if not text or len(text) > 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
