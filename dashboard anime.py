import streamlit as st

import pandas as pd


st.set_page_config(
    page_title="Classificação dos Animes",
    layout="wide"
)

st.title("Bem vindo a classificação dos animes")
st.title("pesquise abaixo o anime de sua preferencia")


# api dos animes e sua avaliação
df_reviews = pd.read_csv("anime.csv")
df_rating = pd.read_csv("rating2.csv")


# filtro de acordo com o número de episodios

# função em relação ao "unknown" da tabela de episodios, numero de episodios desconhecido vai para 0 int
def tratar(valor):
    try:
        return int(valor)
    except:
        return 0


df_reviews["episodes"] = df_reviews["episodes"].apply(tratar)

# controle de max e minimo de episodios a patir do slider
max_episodes = df_reviews["episodes"].max()
min_episodes = df_reviews["episodes"].min()


# slider
max_episodes = st.sidebar.slider(
    "quantidade de episodios", min_episodes, max_episodes, max_episodes)


df_filtrar = df_reviews


df_filtrar = df_reviews[df_reviews["episodes"] <= max_episodes]

st.dataframe(df_filtrar)
