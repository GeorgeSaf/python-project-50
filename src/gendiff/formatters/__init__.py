from .json import format_json
from .plain import format_plain
from .stylish import format_stylish

FORMATTERS = {
    "stylish": format_stylish,
    "plain": format_plain,
    "json": format_json,
}


def format_diff(tree, format_name):
    try:
        formatter = FORMATTERS[format_name]
    except KeyError as error:
        raise ValueError(
            f"Unsupported output format: {format_name}"
        ) from error

    return formatter(tree)
