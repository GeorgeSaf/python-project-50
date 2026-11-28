import json

INDENT_SIZE = 4


def format_value(value, depth):
    if isinstance(value, dict):
        if not value:
            return "{}"

        lines = []

        for key in sorted(value):
            indent = " " * ((depth + 1) * INDENT_SIZE)
            formatted = format_value(value[key], depth + 1)
            lines.append(f"{indent}{key}: {formatted}")

        closing_indent = " " * (depth * INDENT_SIZE)
        return "{\n" + "\n".join(lines) + f"\n{closing_indent}}}"

    if isinstance(value, str):
        return value

    return json.dumps(value, ensure_ascii=False)


def render_nodes(nodes, depth):
    lines = []

    indent = " " * (depth * INDENT_SIZE)
    marker_indent = " " * (depth * INDENT_SIZE - 2)

    for node in nodes:
        key = node["key"]
        kind = node["type"]

        if kind == "nested":
            lines.append(f"{indent}{key}: {{")
            lines.extend(render_nodes(node["children"], depth + 1))
            lines.append(f"{indent}}}")

        elif kind == "changed":
            old_value = format_value(node["old_value"], depth)
            new_value = format_value(node["new_value"], depth)

            lines.append(f"{marker_indent}- {key}: {old_value}")
            lines.append(f"{marker_indent}+ {key}: {new_value}")

        else:
            marker = {
                "added": "+",
                "removed": "-",
                "unchanged": " ",
            }[kind]

            value = format_value(node["value"], depth)
            lines.append(f"{marker_indent}{marker} {key}: {value}")

    return lines


def format_stylish(tree):
    if not tree:
        return "{\n}"

    return "{\n" + "\n".join(render_nodes(tree, 1)) + "\n}"
