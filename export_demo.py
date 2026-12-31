import json
from pathlib import Path
from rent_model import load_data, train_model


def export():
    df = load_data()
    transformer, forest = train_model(df).steps
    numeric, categorical = transformer[1].transformers_[:2]
    def encode(tree, node=0):
        left, right = tree.children_left[node], tree.children_right[node]
        if left == -1:
            return float(tree.value[node, 0, 0])
        return [int(tree.feature[node]), float(tree.threshold[node]),
                encode(tree, left), encode(tree, right)]

    payload = {
        "mu": numeric[1].mean_.tolist(),
        "sd": numeric[1].scale_.tolist(),
        "cats": [a.tolist() for a in categorical[1].categories_],
        "trees": [encode(est.tree_) for est in forest[1].estimators_],
        "stats": {key: [float(group.monthly_rent_kzt.median()), len(group),
                        float(group.Distance_to_MUIT_km.median()),
                        float(group.Distance_to_MUIT_km.min()),float(group.Distance_to_MUIT_km.max())]
                  for key, group in df.groupby("district")}
    }
    folder = Path(__file__).resolve().parent
    page = (folder / "demo_template.html").read_text(encoding="utf-8")
    (folder / "Almaty_Rent.html").write_text(
        page.replace("__MODEL__", json.dumps(payload, separators=(",", ":"))), encoding="utf-8")


if __name__ == "__main__":
    export()
