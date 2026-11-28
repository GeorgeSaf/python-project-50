import json
import sys
from pathlib import Path

import pytest

from gendiff import generate_diff
from gendiff.scripts.gendiff import main

DATA_DIR = Path(__file__).parent / "test_data"


def get_expected():
    return (DATA_DIR / "nested_expected_stylish.txt").read_text(
        encoding="utf-8"
    ).rstrip("\n")


@pytest.mark.parametrize(
    ("first_name", "second_name"),
    [
        ("nested_file1.json", "nested_file2.json"),
        ("nested_file1.yml", "nested_file2.yaml"),
        ("nested_file1.json", "nested_file2.yaml"),
        ("nested_file1.yml", "nested_file2.json"),
    ],
)
def test_nested_diff(first_name, second_name):
    result = generate_diff(
        DATA_DIR / first_name,
        DATA_DIR / second_name,
    )

    assert result == get_expected()


def test_explicit_stylish_format():
    result = generate_diff(
        DATA_DIR / "nested_file1.json",
        DATA_DIR / "nested_file2.json",
        format_name="stylish",
    )

    assert result == get_expected()


@pytest.mark.parametrize("options", [[], ["-f", "stylish"]])
def test_nested_cli(monkeypatch, capsys, options):
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "gendiff",
            *options,
            str(DATA_DIR / "nested_file1.json"),
            str(DATA_DIR / "nested_file2.json"),
        ],
    )

    main()

    assert capsys.readouterr().out == get_expected() + "\n"


def test_list_values_remain_leaf_nodes(tmp_path):
    first = tmp_path / "first.json"
    second = tmp_path / "second.json"

    first.write_text(
        json.dumps({"items": [1, 2]}),
        encoding="utf-8",
    )
    second.write_text(
        json.dumps({"items": [1, 2, 3]}),
        encoding="utf-8",
    )

    expected = (
        "{\n"
        "  - items: [1, 2]\n"
        "  + items: [1, 2, 3]\n"
        "}"
    )

    assert generate_diff(first, second) == expected


def test_unsupported_output_format():
    with pytest.raises(ValueError, match="Unsupported output format"):
        generate_diff(
            DATA_DIR / "nested_file1.json",
            DATA_DIR / "nested_file2.json",
            format_name="unknown",
        )
