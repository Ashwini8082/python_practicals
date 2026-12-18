import pandas as pd
try:
    df=pd.read_csv("data.csv")
    print(df)
except FileNotFoundError:
    print("The file 'data.csv' was not found.")
    