import streamlit as st
from pymongo import MongoClient
import pandas as pd

st.title("🎬 Dashboard Disney+ - Kaggle + MongoDB")

# conectar ao banco
client = MongoClient("mongodb://localhost:27017/")
db = client["disney_data"]
collection = db["titles"]

# carregar dados
data = pd.DataFrame(list(collection.find()))
if "_id" in data.columns:
    data.drop(columns=["_id"], inplace=True)

# filtros interativos
tipo = st.selectbox("Tipo de conteúdo:", ["Todos"] + list(data["type"].dropna().unique()))
if tipo != "Todos":
    data = data[data["type"] == tipo]

pais = st.selectbox("País:", ["Todos"] + sorted(data["country"].dropna().unique()))
if pais != "Todos":
    data = data[data["country"] == pais]

st.metric("Total de títulos", len(data))
st.bar_chart(data["release_year"].value_counts().sort_index())

# top gêneros
st.subheader("Principais gêneros")
if "listed_in" in data.columns:
    generos = data["listed_in"].dropna().str.split(", ").explode()
    st.bar_chart(generos.value_counts().head(10))

# tabela
st.dataframe(data[["title", "type", "release_year", "rating", "country", "listed_in"]].head(20))
