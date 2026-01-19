import pandas as pd
from file_parser import parse_file

try:
    result = parse_file("sample_data.csv")
    print("SUCCESS")
    print("Metadata:", result["metadata"])
    print("Dataframe sample:")
    print(result["dataframe"].head())
except Exception as e:
    print("FAILED")
    print("Error:", str(e))