"""Validate frozen EvoGuidance requests, predictions, and evaluation totals."""
import hashlib
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FUSION = ROOT / "05_fusion"


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def sha(path):
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def ids(rows):
    values = [int(row["warning_id"]) for row in rows]
    assert len(values) == len(set(values)) == 1027
    return set(values)


def score(pred, gt):
    counts = Counter((gt[i], pred[i]) for i in gt)
    return tuple(counts[pair] for pair in (("TP", "TP"), ("FP", "TP"),
                                          ("TP", "FP"), ("FP", "FP")))


def main():
    benchmark = load(ROOT / "01_dataset/processed/benchmark/benchmark_warnings_1027.json")
    gt_rows = load(ROOT / "04_analysis/ground_truth/ground_truth_labels_1027.json")
    gt = {int(row["warning_id"]): row["ground_truth_label"] for row in gt_rows}
    facts = load(FUSION / "data/cross_version_matching_1027.json")
    facts_by_id = {int(row["warning_id"]): row["cross_version_matching"] for row in facts}
    expected_ids = ids(benchmark)
    assert ids(gt_rows) == ids(facts) == expected_ids
    assert Counter(gt.values()) == {"TP": 54, "FP": 973}
    config = load(FUSION / "run_config.json")
    released_hashes = load(FUSION / "release_hashes.json")
    for name, digest in released_hashes.items():
        assert sha(FUSION / name) == digest, name
    expected = {"deepseek_v4_flash": (25, 95, 29, 878),
                "gpt_6_luna": (44, 493, 10, 480)}
    for model in expected:
        folder = FUSION / model
        request_path = folder / "requests_1027.json"
        prediction_path = folder / "predictions_1027.json"
        requests = load(request_path)
        responses = load(folder / "responses_1027.json")
        predictions = load(prediction_path)
        assert ids(requests) == ids(responses) == ids(predictions) == expected_ids
        recorded = config["models"][model]
        assert sha(request_path) == recorded["request_file_sha256"]
        assert sha(prediction_path) == recorded["prediction_file_sha256"]
        request_by_id = {int(row["warning_id"]): row for row in requests}
        response_by_id = {int(row["warning_id"]): row for row in responses}
        pred_by_id = {int(row["warning_id"]): row for row in predictions}
        for warning_id in expected_ids:
            request = request_by_id[warning_id]
            content = {key: value for key, value in request.items() if key != "request_sha256"}
            digest = hashlib.sha256(json.dumps(content, sort_keys=True,
                                                ensure_ascii=False).encode("utf-8")).hexdigest()
            assert request["request_sha256"] == digest
            assert response_by_id[warning_id]["request_sha256"] == digest
            assert pred_by_id[warning_id]["request_sha256"] == digest
            assert request["model"] == recorded["model_id"]
            assert request["generation_config"] == recorded["generation_config"]
            message = request["messages"][-1]["content"]
            first_object = message.find("{\n")
            assert first_object >= 0
            warning, end = json.JSONDecoder().raw_decode(message[first_object:])
            assert not message[first_object + end:].strip()
            assert int(warning["id"]) == warning_id
            assert warning["cross_version_matching"] == facts_by_id[warning_id]
        pred = {warning_id: row["label"] for warning_id, row in pred_by_id.items()}
        assert set(pred.values()) <= {"TP", "FP"}
        result = score(pred, gt)
        assert result == expected[model], (model, result)
        print(model, "IDs=1027", "TP/FP/FN/TN=", result,
              "parse_status=", dict(Counter(row["parse_status"] for row in predictions)))
    print("EvoGuidance release validation passed.")


if __name__ == "__main__":
    main()
