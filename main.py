import os
import sys

TEXT = "Ibu sudah masak sayur lodeh, pulang makan dulu, jangan jajan di luar terus."

DEFAULT_OUTPUT = "/output/entry.txt"


def resolve_output_path(argv):
    if len(argv) > 1:
        return argv[1]
    return DEFAULT_OUTPUT


def write_entry(path, text):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main(argv):
    write_entry(resolve_output_path(argv), TEXT)


if __name__ == "__main__":
    main(sys.argv)
