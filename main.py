import os

LINE = "My cat booked a 4 a.m. staff meeting on my chest and pinned me there till he purred, 'Motion carried.'"


def write_line(path):
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    write_line(path)
    os.chmod(path, 0o644)
    try:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        write_line(local)
    except OSError:
        pass


if __name__ == "__main__":
    main()
