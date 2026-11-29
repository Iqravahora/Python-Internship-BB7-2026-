import pandas as pd
import os

folder = os.path.dirname(__file__)
file_path = os.path.join(folder, "products.csv")

df = pd.read_csv(file_path)


filtered_df = df[df['Price'] > 5000]

print("products with price > 5000:")
print(filtered_df)