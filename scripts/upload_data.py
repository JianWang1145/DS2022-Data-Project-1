import argparse
import os
from pymongo import MongoClient
from data_transformation import read_data

def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Upload CLL clinical data to MongoDB"
    )
    parser.add_argument("--database", required=True)
    parser.add_argument("--collection", required=True)
    parser.add_argument("--file", default="transformed_data.json")

    return parser.parse_args()

def connect_database():
    url = os.environ["MONGODB_ATLAS_URL"]
    user = os.environ["MONGODB_ATLAS_USER"]
    pwd = os.environ["MONGODB_ATLAS_PWD"]

    client = MongoClient(
        url,
        username=user,
        password=pwd
    )
    return client

def upload_data(client, data, database_name, collection_name):
    
    if not data:
        raise ValueError("No data to upload")
    
    db = client[database_name]
    collection = db[collection_name]
    
    for record in data:
        collection.update_one(
            {"patientId": record["patientId"]},
            {"$set": record},
            upsert=True
        )


if __name__ == "__main__":
    args = parse_arguments()
    data = read_data(args.file)

    with connect_database() as client:
        upload_data(
            client,
            data,
            args.database,
            args.collection
        )

