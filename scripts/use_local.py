from data_transformation import read_data
from data_extraction import save_data
import sys

LOCAL_DATA = "local_data.json"

def use_local(file_name):
    data = read_data(file_name)

    if not data:
        raise ValueError("Local data is empty")

    return data

if __name__ == "__main__":
    file_name = sys.argv[1] if len(sys.argv) > 1 else "local_data.json"
    data = use_local(file_name)
    save_data(data, "pipeline_input.json")