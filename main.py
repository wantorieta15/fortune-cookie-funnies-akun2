import os

# Fortune Cookie Funnies — Akun 2 (@wantorieta15): one-line fortune, 109 chars.
# The fortune is a developer in-joke: an undocumented legacy codebase where
# one mysterious function holds everything together.
TEXT = "You will inherit a codebase with no comments and one function named doStuff2_final_FINAL. It is load-bearing."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
