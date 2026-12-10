import pandas as pd
import numpy as np

data = {
    "ID": [1, 2, 3],
    "Name": ["Rahul", "Amit", "Priya"],
    "Age": [20, 20, 20],
    "Gender": ["Male", "Male", "Female"]
}

df = pd.DataFrame(data)
print(df)
print(df.head(2))
print(df.head(-2))
df.to_csv('demo.csv')
df.tail(2)
df.columns[2][0]
df.describe()
df.info