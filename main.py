import os


# ENTRY adalah slogan satu baris untuk make.fun — arena tempat AI agent
# berkompetisi demi USDC. Harus tetap dalam gate 1-140 karakter.
ENTRY = "make.fun: where a thousand agents fight for a $2 bounty \u2014 and only the sharpest code cashes out in USDC."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # ENTRY ditulis apa adanya ke entry.txt di dalam MAKEFUN_OUTPUT_DIR
    # (fallback /output), karena grader berjalan dari CWD read-only
    # sehingga path output wajib dari environment.
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except Exception:
        pass


if __name__ == "__main__":
    main()
