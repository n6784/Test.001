import pandas as pd

csv_path = r"C:\Users\Zaidz\Desktop\recommender\Data\anime.csv"
df = pd.read_csv(csv_path, encoding="utf-8", on_bad_lines="skip")
print(df.columns.tolist())