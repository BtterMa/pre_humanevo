import argparse
import json
import os


MODEL_NAMES = ("claude", "gpt", "gemini", "minimax")
JAVA_RESULT_PATHS = [
    r"D:\temp_HumanEvo\HumanEvo\no_rag_approach\results_Java_claude.jsonl",
    r"D:\temp_HumanEvo\HumanEvo\no_rag_approach\results_Java_gpt.jsonl",
    r"D:\temp_HumanEvo\HumanEvo\no_rag_approach\results_Java_gemini.jsonl",
    r"D:\temp_HumanEvo\HumanEvo\no_rag_approach\results_Java_minimax.jsonl",
    r"D:\temp_HumanEvo\HumanEvo\retrieval_based_approach\retrieval_results_java_claude.jsonl",
    r"D:\temp_HumanEvo\HumanEvo\retrieval_based_approach\retrieval_results_java_gpt.jsonl",
    r"D:\temp_HumanEvo\HumanEvo\retrieval_based_approach\retrieval_results_java_gemini.jsonl",
    r"D:\temp_HumanEvo\HumanEvo\retrieval_based_approach\retrieval_results_java_minimax.jsonl",
    r"D:\temp_HumanEvo\HumanEvo\static_based_approach\static_results_java_local_claude.jsonl",
    r"D:\temp_HumanEvo\HumanEvo\static_based_approach\static_results_java_local_gpt.jsonl",
    r"D:\temp_HumanEvo\HumanEvo\static_based_approach\static_results_java_local_gemini.jsonl",
    r"D:\temp_HumanEvo\HumanEvo\static_based_approach\static_results_java_local_import_claude.jsonl",
    r"D:\temp_HumanEvo\HumanEvo\static_based_approach\static_results_java_local_import_gpt.jsonl",
    r"D:\temp_HumanEvo\HumanEvo\static_based_approach\static_results_java_local_import_gemini.jsonl",
    r"D:\temp_HumanEvo\HumanEvo\static_based_approach\static_results_java_local_sim_claude.jsonl",
    r"D:\temp_HumanEvo\HumanEvo\static_based_approach\static_results_java_local_sim_gpt.jsonl",
    r"D:\temp_HumanEvo\HumanEvo\static_based_approach\static_results_java_local_sim_gemini.jsonl",
    r"D:\temp_HumanEvo\HumanEvo\static_based_approach\static_results_java_local_sibling_claude.jsonl",
    r"D:\temp_HumanEvo\HumanEvo\static_based_approach\static_results_java_local_sibling_gpt.jsonl",
    r"D:\temp_HumanEvo\HumanEvo\static_based_approach\static_results_java_local_sibling_gemini.jsonl",
    # Add the 4 minimax static Java result paths here when they exist.
]


def normalize_result_name(filename):
    name = filename
    for suffix in [".jsonl.all", ".jsonl", ".json"]:
        if name.endswith(suffix):
            return name[: -len(suffix)]
    return name


def infer_result_identity(path):
    filename = os.path.basename(path)
    lower_name = filename.lower()
    if "java" not in lower_name:
        return None

    model = None
    stem = normalize_result_name(filename).lower()
    for candidate in MODEL_NAMES:
        if stem.endswith("_" + candidate) or stem == candidate or ("_" + candidate + "_") in stem:
            model = candidate
            break
    if model is None:
        return None

    parent = os.path.basename(os.path.dirname(path)).lower()
    strategy = None
    if parent == "no_rag_approach":
        strategy = "norag"
    elif parent == "retrieval_based_approach":
        strategy = "retrieval"
    elif parent == "static_based_approach":
        if "local_import" in stem:
            strategy = "local_import"
        elif "local_sibling" in stem:
            strategy = "local_sibling"
        elif "local_sim" in stem:
            strategy = "local_sim"
        elif "local" in stem:
            strategy = "local"

    if strategy is None:
        return None

    return {
        "strategy": strategy,
        "model": model,
        "dir_name": f"{strategy}__{model}",
    }


def count_rows(path):
    if path.endswith((".jsonl", ".jsonl.all")):
        count = 0
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    count += 1
        return count

    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return len(data) if isinstance(data, list) else 1


def scan_result_sets():
    result_sets = []
    seen = {}
    for path in JAVA_RESULT_PATHS:
        if not os.path.exists(path):
            result_sets.append(
                {
                    "dir_name": "missing",
                    "strategy": "missing",
                    "model": "missing",
                    "path": path,
                    "rows": 0,
                    "missing": True,
                }
            )
            continue

        identity = infer_result_identity(path)
        if identity is None:
            raise ValueError(f"Could not infer strategy/model from path: {path}")

        dir_name = identity["dir_name"]
        if dir_name in seen:
            raise ValueError(
                f"Duplicate result identity {dir_name} detected:\n"
                f"  - {seen[dir_name]}\n"
                f"  - {path}"
            )
        seen[dir_name] = path
        result_sets.append(
            {
                "dir_name": dir_name,
                "strategy": identity["strategy"],
                "model": identity["model"],
                "path": path,
                "rows": count_rows(path),
                "missing": False,
            }
        )
    return sorted(result_sets, key=lambda x: (x["strategy"], x["model"]))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true", help="Print JSON instead of a plain-text preview.")
    args = parser.parse_args()

    result_sets = scan_result_sets()
    if args.json:
        print(json.dumps(result_sets, ensure_ascii=False, indent=2))
        return

    if not result_sets:
        print("No Java result files matched the current strategy/model rules.")
        return

    print(f"Matched {len(result_sets)} Java result sets:\n")
    for item in result_sets:
        print(f"{item['dir_name']}")
        print(f"  rows: {item['rows']}")
        print(f"  path: {item['path']}")
        if item.get("missing"):
            print("  status: missing")


if __name__ == "__main__":
    raise SystemExit(main())
