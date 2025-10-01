import csv

def load_dataset(path="E:\ADMP\Academic projects\Pyhton_Task_1"):
    # Column headers based on people.details / UCI Adult dataset
    columns = [
        "age", "workclass", "fnlwgt", "education", "education_num",
        "marital_status", "occupation", "relationship", "race", "sex",
        "capital_gain", "capital_loss", "hours_per_week", "native_country", "income"
    ]

    data = {}
    with open(path, newline='') as f:
        rdr = csv.reader(f)
        for i, row in enumerate(rdr, 1):
            # skip empty rows
            if not row or all(col.strip() == "" for col in row):
                continue
            # map each value to its header
            record = {columns[j]: row[j].strip() for j in range(len(columns))}
            data[str(i)] = record

    return data
