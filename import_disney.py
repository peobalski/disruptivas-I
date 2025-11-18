from pymongo import MongoClient
import pandas as pd

# conectar ao MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["disney_data"]
collection = db["titles"]

# carregar dataset
df = pd.read_csv("data/disney_plus_titles.csv")

# converter NaN para None
df = df.where(pd.notnull(df), None)

# inserir no MongoDB
collection.insert_many(df.to_dict("records"))
print("Dados do Disney+ inseridos com sucesso!")
