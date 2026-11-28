from pathlib import Path

from .diff import build_diff
from .formatters import format_diff
from .parser import parse


def load_file(filepath):
    path = Path(filepath)
    content = path.read_text(encoding="utf-8")
    return parse(content, path.suffix.lower())



def generate_diff(first_file, second_file, format_name="stylish"):
    first_data = load_file(first_file)
    second_data = load_file(second_file)

    tree = build_diff(first_data, second_data)

    return format_diff(tree, format_name)
