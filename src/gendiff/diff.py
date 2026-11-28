def build_diff(first_data, second_data):
    nodes = []

    for key in sorted(first_data.keys() | second_data.keys()):
        if key not in first_data:
            nodes.append({
                "key": key,
                "type": "added",
                "value": second_data[key],
            })
        elif key not in second_data:
            nodes.append({
                "key": key,
                "type": "removed",
                "value": first_data[key],
            })
        else:
            first_value = first_data[key]
            second_value = second_data[key]

            if isinstance(first_value, dict) and isinstance(
                second_value, dict
            ):
                nodes.append({
                    "key": key,
                    "type": "nested",
                    "children": build_diff(
                        first_value, second_value
                    ),
                })
            elif (
                type(first_value) is type(second_value)
                and first_value == second_value
            ):
                nodes.append({
                    "key": key,
                    "type": "unchanged",
                    "value": first_value,
                })
            else:
                nodes.append({
                    "key": key,
                    "type": "changed",
                    "old_value": first_value,
                    "new_value": second_value,
                })

    return nodes
