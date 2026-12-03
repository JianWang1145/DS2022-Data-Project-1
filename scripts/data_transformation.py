import json
import pandas as pd
from pathlib import Path

FILE_NAME = "transformed_data.json"

def read_data(file_name):
    input_dir = Path(__file__).resolve().parent.parent / "data"
    input_file= input_dir/file_name

    with open(input_file, "r", encoding="utf-8") as f:
        data = json.load(f) 

    return data

def format_change(data):
    data_wide = data.pivot(
        index = "patientId",
        columns = "clinicalAttributeId",
        values="value"
    )
    data_wide = data_wide.reset_index()
    data_wide.columns.name = None
    return data_wide

def clean_data(data):
    data_clean = data.copy()
    data_clean = data_clean.replace(r"^\s*$", pd.NA, regex=True)
    data_clean["TREATMENT_AFTER_SAMPLING"] = (
        data_clean["TREATMENT_AFTER_SAMPLING"].fillna("N/A")
    )
    data_clean = data_clean.dropna()
    return data_clean

def save_data(data, file_name):
    output_dir = Path(__file__).resolve().parent.parent / "data"
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / file_name
    data.to_json(output_file, orient="records", indent=4)

if __name__ == "__main__":
    data = read_data("pipeline_input.json")
    data = pd.DataFrame(data)

    data_wide = format_change(data)
    data_clean = clean_data(data_wide)
    save_data(data_clean, FILE_NAME)
