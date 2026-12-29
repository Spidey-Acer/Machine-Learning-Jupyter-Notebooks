"""Exercise the saved notebook's definitions without running its data cells."""
import ast
import json
from pathlib import Path

import numpy as np
import pandas as pd

book = json.loads((Path(__file__).parents[1] / "network-threats.ipynb").read_text(encoding="utf8"))
scope = {"np": np, "pd": pd}
for cell in book["cells"]:
    if cell["cell_type"] == "code":
        tree = ast.parse("".join(cell["source"]))
        tree.body = [node for node in tree.body if isinstance(node, ast.FunctionDef)
                     or (isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name)
                         and node.targets[0].id in {"SEED", "FEATURES", "PORT", "NORMAL"})]
        exec(compile(tree, "<notebook>", "exec"), scope)


def sample():
    df = pd.DataFrame({c: np.repeat(np.arange(90, dtype="float32"), 2)
                       for c in scope["FEATURES"]})
    df["Packet Length Std"] += np.tile([.1, .2], 90)
    df["Destination Port"] = np.arange(len(df))
    df["Label"] = np.tile(["BENIGN", "A", "A", "B", "B", "BENIGN"], 30)
    return pd.concat([df, df.iloc[:5]], ignore_index=True)


def test_disjoint_rows_and_rounded_inputs():
    df = sample()
    _, part = scope["partition"](df)
    assert set(part) == {0, 1, 2}
    assert np.array_equal(part, scope["partition"](df)[1])
    assert pd.Series(part).groupby(df["Flow Duration"]).nunique().max() == 1


def test_behavior_only():
    df = sample()
    x = scope["inputs"](df)
    assert {"Label", "Destination Port"}.isdisjoint(x.columns)
    pd.testing.assert_frame_equal(x, scope["inputs"](df.drop(columns=["Label", "Destination Port"])))


def test_omitted_kind_excluded_from_fit_and_tuning():
    labels = np.tile(["BENIGN", "A", "B"], 3)
    part = np.repeat([0, 1, 2], 3)
    for omitted in ("A", "B"):
        for split, mask in enumerate(scope["development"](labels, part, omitted)):
            np.testing.assert_array_equal(mask, (part == split) & (labels != omitted))
