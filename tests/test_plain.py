import json
import sys
from pathlib import Path

import pytest

from gendiff import generate_diff
from gendiff.scripts.gendiff import main

DATA_DIR = Path(__file__).parent / "test_data"


def get_expected():
    return (DATA_DIR / "plain_expected.txt").read_text(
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
def test_plain_diff(first_name, second_name):
    result = generate_diff(
        DATA_DIR / first_name,
        DATA_DIR / second_name,
        "plain",
    )

    assert result == get_expected()


@pytest.mark.parametrize("option", ["-f", "--format"])
def test_plain_cli(monkeypatch, capsys, option):
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "gendiff",
            option,
            "plain",
            str(DATA_DIR / "nested_file1.json"),
            str(DATA_DIR / "nested_file2.json"),
        ],
    )

    main()

    assert capsys.readouterr().out == get_expected() + "\n"


def test_plain_list_and_quotes(tmp_path):
    first = tmp_path / "first.json"
    second = tmp_path / "second.json"

    first.write_text("{}", encoding="utf-8")
    second.write_text(
        json.dumps({
            "items": [1, 2],
            "message": "it's fine",
        }),
        encoding="utf-8",
    )

    expected = (
        "Property 'items' was added with value: [complex value]\n"
        "Property 'message' was added with value: 'it\\'s fine'"
    )

    assert generate_diff(first, second, "plain") == expected


def test_plain_unchanged_files():
    filepath = DATA_DIR / "nested_file1.json"

    assert generate_diff(filepath, filepath, "plain") == ""
