"""Instantiate the English NGPLv3 terms and the matching Chinese translation."""
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
NAMES = ("LICENSE", "LICENSE.zh-CN")


def field(text):
    value = text.strip()
    if not value or len(text.splitlines()) != 1 or "{{" in text or "}}" in text:
        raise argparse.ArgumentTypeError("Use a non-empty, single-line attribution.")
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    for key in ("project", "repository", "author"):
        parser.add_argument("--" + key, required=True, type=field)
    options = parser.parse_args()
    output = options.directory.resolve()
    output.mkdir(parents=True, exist_ok=True)
    if any((output / name).exists() or (output / name).is_symlink() for name in NAMES):
        parser.error("A license already exists. Render into a new directory for review.")
    values = {k.upper(): v for k, v in vars(options).items() if k != "directory"}
    rendered = {}
    for name in NAMES:
        source = (ROOT / name).read_text(encoding="utf-8")
        rendered[name] = re.sub(r"{{([A-Z]+)}}", lambda m: values[m[1]], source)
    for name, text in rendered.items():
        with (output / name).open("x", encoding="utf-8", newline="\n") as stream:
            stream.write(text)
        print(output / name)


if __name__ == "__main__":
    main()
