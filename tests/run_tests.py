import sys
import json
from pathlib import Path
import pandas as pd

TEST_DIR = Path(__file__).resolve().parent
PROJECT_DIR = TEST_DIR.parent

sys.path.insert(0, str(PROJECT_DIR / "scripts"))

from use_local import use_local
from data_extraction import save_data as save_raw_data
from data_transformation import read_data, format_change
from data_transformation import save_data as save_transformed_data
from data_transformation import read_data, format_change, clean_data


INPUT_DIR = TEST_DIR / "sample_input"
OUTPUT_DIR = TEST_DIR / "sample_output"
KNOWN_DIR = TEST_DIR / "known_output"
TEST_CASES = [
    "extraction",
    "pivot",
    "cleaning",
    "loading",
    "pipeline"
]


def run_extraction():
    data = use_local(INPUT_DIR / "extraction.json")

    save_raw_data(data, OUTPUT_DIR / "extraction.json")

def run_pivot():
    data = read_data(INPUT_DIR / "pivot.json")
    data = pd.DataFrame(data)
    data = format_change(data)

    save_transformed_data(data, OUTPUT_DIR / "pivot.json")

def run_cleaning():
    data = read_data(INPUT_DIR / "cleaning.json")
    data = pd.DataFrame(data)
    data = clean_data(data)

    save_transformed_data(data, OUTPUT_DIR / "cleaning.json")

def run_loading():
    data = read_data(INPUT_DIR / "loading.json")
    data = pd.DataFrame(data)

    save_transformed_data(data, OUTPUT_DIR / "loading.json")

def run_pipeline():
    data = use_local(INPUT_DIR / "pipeline.json")
    data = pd.DataFrame(data)
    data = format_change(data)
    data = clean_data(data)

    save_transformed_data(data, OUTPUT_DIR / "pipeline.json")

def compare_outputs():
    passed = 0

    for name in TEST_CASES:
        actual_file = OUTPUT_DIR / f"{name}.json"
        known_file = KNOWN_DIR / f"{name}.json"

        with open(actual_file, "r", encoding="utf-8") as f:
            actual = json.load(f)

        with open(known_file, "r", encoding="utf-8") as f:
            expected = json.load(f)

        if actual == expected:
            print(f"[PASS] {name}")
            passed += 1
        else:
            print(f"[FAIL] {name}")

    print(f"\n{passed}/{len(TEST_CASES)} tests passed")

    return passed == len(TEST_CASES)

if __name__ == "__main__":
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    for name in TEST_CASES:
        (OUTPUT_DIR / f"{name}.json").unlink(missing_ok=True)

    run_extraction()
    run_pivot()
    run_cleaning()
    run_loading()
    run_pipeline()

    sys.exit(0 if compare_outputs() else 1)