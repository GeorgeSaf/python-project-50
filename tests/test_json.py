import json
import sys
from pathlib import Path

import pytest

from gendiff import generate_diff
from gendiff.scripts.gendiff import main

DATA_DIR = Path(__file__).parent / "test_data"

FILE_PAIRS = [
    ("nested_file1.json", "nested_file2.json"),
    ("nested_file1.yml", "nested_file2.yaml"),
    ("nested_file1.json", "nested_file2.yaml"),
    ("nested_file1.yml", "nested_file2.json"),
]


@pytest.mark.parametrize(("first_name", "second_name"), FILE_PAIRS)
def test_json_with_all_input_formats(first_name, second_name):
    result = generate_diff(
        DATA_DIR / first_name,
        DATA_DIR / second_name,
        "json",
    )

    tree = json.loads(result)

    reference = json.loads(
        generate_diff(
            DATA_DIR / "nested_file1.json",
            DATA_DIR / "nested_file2.json",
            "json",
        )
    )

    assert tree == reference
    assert result == json.dumps(
        tree, indent=4, ensure_ascii=False
    )
    assert [node["key"] for node in tree] == [
        "common", "group1", "group2", "group3"
    ]


@pytest.mark.parametrize("flag", ["-f", "--format"])
@pytest.mark.parametrize(
    ("first_name", "second_name"),
    [
        ("nested_file1.json", "nested_file2.json"),
        ("nested_file1.yml", "nested_file2.yaml"),
    ],
)
def test_json_cli(monkeypatch, capsys, flag, first_name, second_name):
    first = DATA_DIR / first_name
    second = DATA_DIR / second_name

    monkeypatch.setattr(
        sys,
        "argv",
        ["gendiff", flag, "json", str(first), str(second)],
    )

    main()

    actual = json.loads(capsys.readouterr().out)
    expected = json.loads(generate_diff(first, second, "json"))

    assert actual == expected


def test_json_preserves_node_types(tmp_path):
    first = tmp_path / "first.json"
    second = tmp_path / "second.json"

    first.write_text(
        json.dumps({
            "section": {
                "changed": True,
                "same": 42,
                "removed": "old",
                "deep": {"value": 1},
            },
            "lost": {"x": 1},
            "switch": [1, 2],
            "unchanged": None,
        }),
        encoding="utf-8",
    )

    second.write_text(
        json.dumps({
            "section": {
                "changed": None,
                "same": 42,
                "added": False,
                "deep": {"value": 2},
            },
            "new": [1, 2],
            "switch": {"k": "v"},
            "unchanged": None,
        }),
        encoding="utf-8",
    )

    expected = [
        {
            "key": "lost",
            "type": "removed",
            "value": {"x": 1},
        },
        {
            "key": "new",
            "type": "added",
            "value": [1, 2],
        },
        {
            "key": "section",
            "type": "nested",
            "children": [
                {
                    "key": "added",
                    "type": "added",
                    "value": False,
                },
                {
                    "key": "changed",
                    "type": "changed",
                    "old_value": True,
                    "new_value": None,
                },
                {
                    "key": "deep",
                    "type": "nested",
                    "children": [
                        {
                            "key": "value",
                            "type": "changed",
                            "old_value": 1,
                            "new_value": 2,
                        },
                    ],
                },
                {
                    "key": "removed",
                    "type": "removed",
                    "value": "old",
                },
                {
                    "key": "same",
                    "type": "unchanged",
                    "value": 42,
                },
            ],
        },
        {
            "key": "switch",
            "type": "changed",
            "old_value": [1, 2],
            "new_value": {"k": "v"},
        },
        {
            "key": "unchanged",
            "type": "unchanged",
            "value": None,
        },
    ]

    result = generate_diff(first, second, "json")

    assert json.loads(result) == expected
    assert result == json.dumps(
        expected, indent=4, ensure_ascii=False
    )


def test_stylish_remains_default():
    first = DATA_DIR / "nested_file1.json"
    second = DATA_DIR / "nested_file2.json"

    assert generate_diff(first, second) == generate_diff(
        first, second, "stylish"
    )

    assert generate_diff(first, second, "plain").startswith(
        "Property"
    )
