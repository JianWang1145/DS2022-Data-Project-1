# DS2022-Data-Project-1

## Project Overview

This project uses patient-level clinical data from the Chronic Lymphocytic Leukemia (Broad, Nature Genetics 2022) study available through cBioPortal (Under the TCGA program that is affiliated to the NCI). The pipeline retrieves patient-level data, transforms the original long format to wide format, cleans the data, and exports the transformed data into JSON format. Eventually, the transformed data gets uploaded to a MongoDB cluster. 

### Data Source:

https://www.cbioportal.org/study/summary?id=cll_broad_2022

API endpoint: https://www.cbioportal.org/api/studies/cll_broad_2022/clinical-data?clinicalDataType=PATIENT

## Pipeline Architechture

![Pipeline Architecture](assets/architecture_diagram.png)

## Commands

### Build

```bash
docker build -t project1_fcc6wd:1.2 .
```

### Run

Running the command with API:

```bash
docker run --rm \
    -v "$PWD/data:/app/data" \
    project1_fcc6wd:1.2
```

You can also run the pipeline with local data:

```bash
docker run --rm --network none \
    -v "$PWD/data:/app/data" \
    project1_fcc6wd:1.2 --local
```

Running datasets locally would require loading the data into the data/ directory under the file name "local_data.json". (**The local data must be in exactly the same format as the dataset extracted from cBioPortal**)

**The repository comes with its own sample dataset**

Run the pipeline with the sample dataset by using the follow command:

```bash
docker run --rm --network none \
    -v "$PWD/data:/app/data" \
    project1_fcc6wd:1.2 --sample
```

Uploading data to MongoDB Cluster:

```bash
docker run --rm \
    -v "$PWD/data:/app/data" \
    -e MONGODB_ATLAS_URL \
    -e MONGODB_ATLAS_USER \
    -e MONGODB_ATLAS_PWD \
    project1_fcc6wd:1.2 \
    --database cll \
    --collection patients
```

### Environment Variables

**If the user wants to upload the data to their own cluster, they must have the following environment variables set in .bashrc**

"MONGODB_ATLAS_URL"

"MONGODB_ATLAS_USER"

"MONGODB_ATLAS_PWD"

## Testing

Sample_input/ and known_output/ directories under the tests/ directory hold a set of sample inputs and expected outputs. The testing script runs the existing functions using the sample inputs and saves them into another directory called sample_output. It would then compare the files in sample_output with the files in knwon_output. 

Run testing using the following commands:

```bash
docker run --rm --network none \
    --entrypoint uv \
    project1_fcc6wd:1.2 \
    run --no-sync python tests/run_tests.py
```

## GHCR

The container used for this project is uploaded to GHCR

link: https://github.com/JianWang1145/DS2022-Data-Project-1/pkgs/container/ds2022-data-project-1

Connect with the following command:

```bash
docker pull ghcr.io/jianwang1145/ds2022-data-project-1:1.2
```