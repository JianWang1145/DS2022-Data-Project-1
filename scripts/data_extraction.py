import requests
import json
from pathlib import Path
BASEURL = "https://www.cbioportal.org/api"
STUDY_ID = "cll_broad_2022"
FILE_NAME = "pipeline_input.json"

def extract_data():

    url = f"{BASEURL}/studies/{STUDY_ID}/clinical-data"

    params = {
        "clinicalDataType": "PATIENT"
    }

    response = requests.get(url, params=params, timeout=60)
    response.raise_for_status()

    return response.json()

def data_stats(data):
    patient_ids = set()
    attributes = set()
    for record in data:
        patient_ids.add(record["patientId"])
        attributes.add(record["clinicalAttributeId"])
    
    return patient_ids, attributes

def save_data(data, file_name):
    output_dir = Path(__file__).resolve().parent.parent / "data"
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / file_name
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

if __name__ == "__main__":
    data = extract_data()
    patient_ids, attributes = data_stats(data)
    save_data(data, FILE_NAME)
