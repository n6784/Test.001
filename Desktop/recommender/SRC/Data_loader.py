import pandas as pd

class animedataloader():
    def __init__(self, original_csv: str, processed_csv: str):
        self.original_csv = original_csv
        self.processed_csv = processed_csv

    def load_and_process(self):
        df = pd.read_csv(self.original_csv, encoding='utf-8', on_bad_lines='skip').dropna()

        # must match your CSV header spelling
        required_columns = {"Name", "Genres", "sypnopsis"}

        missing = required_columns - set(df.columns)
        if missing:
            raise ValueError(f"Missing columns in CSV File: {missing}")

        df["combinedinfo"] = (
            "Name: " + df["Name"] +
            " Synopsis: " + df["sypnopsis"] +
            " Genres: " + df["Genres"]
        )

        df[["combinedinfo"]].to_csv(self.processed_csv, index=False, encoding="utf-8")

        return self.processed_csv

    
