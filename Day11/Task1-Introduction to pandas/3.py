import pandas as pd
import os

folder = os.path.dirname(__file__)
file_path = os.path.join(folder,"marks.csv")

df = pd.read_csv(file_path)

avg = df["Maths"].mean()
print("Average Maths:", avg)

topper = df.loc[df["Maths"].idxmax()]
print("Topper in Maths:")
print(topper)