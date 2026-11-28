import pandas as pd 
import os

folder = os.path.dirname(__file__)
file__path = os.path.join(folder, "products.csv")


df = pd.read_csv(file__path)
print(df.head(4))
print("Shape:", df.shape)
