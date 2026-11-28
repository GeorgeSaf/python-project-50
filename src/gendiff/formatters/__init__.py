from .stylish import format_stylish

FORMATTERS = {
    "stylish": format_stylish,
}


def format_diff(tree, format_name):
    try:
        formatter = FORMATTERS[format_name]
    except KeyError as error:
        raise ValueError(
            f"Unsupported output format: {format_name}"
        ) from error

    return formatter(tree)
