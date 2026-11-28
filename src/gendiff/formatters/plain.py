import json


def format_value(value):
    if isinstance(value, (dict, list)):
        return "[complex value]"

    if isinstance(value, str):
        escaped = value.replace("\\", "\\\\").replace("'", "\\'")
        return f"'{escaped}'"

    return json.dumps(value, ensure_ascii=False)


def render_nodes(nodes, parent_path=""):
    lines = []

    for node in nodes:
        key = node["key"]
        kind = node["type"]

        path = f"{parent_path}.{key}" if parent_path else key

        if kind == "nested":
            lines.extend(
                render_nodes(node["children"], path)
            )

        elif kind == "added":
            value = format_value(node["value"])

            lines.append(
                f"Property '{path}' was added with value: {value}"
            )

        elif kind == "removed":
            lines.append(
                f"Property '{path}' was removed"
            )

        elif kind == "changed":
            old_value = format_value(node["old_value"])
            new_value = format_value(node["new_value"])

            lines.append(
                f"Property '{path}' was updated. "
                f"From {old_value} to {new_value}"
            )

    return lines


def format_plain(tree):
    return "\n".join(render_nodes(tree))
