import ast
import re
from pathlib import Path


def load_parser():
    source = Path(__file__).parents[1] / "fach.py"
    tree = ast.parse(source.read_text())
    function = next(
        node for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name == "parse_lipid_annotation"
    )
    namespace = {"re": re}
    exec(compile(ast.Module([function], type_ignores=[]), str(source), "exec"), namespace)
    return namespace["parse_lipid_annotation"]


def test_numeric_and_hyphenated_lipid_class_is_parsed():
    parse = load_parser()

    assert parse("2-OH FA Cer 42:2") == ["2_OH_FA_Cer", "42", "2"]
    assert parse("Hex2Cer 42:2") == ["Hex2Cer", "42", "2"]
