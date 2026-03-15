import datetime as dt

import pandas as pd
import streamlit as st


st.set_page_config(
    page_title="IT Asset Management Dashboard",
    layout="wide",
)


def load_initial_data() -> pd.DataFrame:
    today = dt.date.today()
    data = [
        {
            "Equipamento": "Notebook Dell Latitude",
            "Responsavel": "Ana Souza",
            "Status": "Ativo",
            "Ultima manutencao": today - dt.timedelta(days=90),
            "Proxima manutencao": today + dt.timedelta(days=90),
        },
        {
            "Equipamento": "Servidor HP ProLiant",
            "Responsavel": "Carlos Lima",
            "Status": "Manutencao",
            "Ultima manutencao": today - dt.timedelta(days=10),
            "Proxima manutencao": today + dt.timedelta(days=20),
        },
        {
            "Equipamento": "Switch Cisco 2960",
            "Responsavel": "Mariana Alves",
            "Status": "Inativo",
            "Ultima manutencao": today - dt.timedelta(days=200),
            "Proxima manutencao": today + dt.timedelta(days=60),
        },
    ]
    return pd.DataFrame(data)


if "assets" not in st.session_state:
    st.session_state["assets"] = load_initial_data()


st.title("IT Asset Management Dashboard")
st.caption("Gerenciamento simples de ativos de TI")

assets_df = st.session_state["assets"]


total_assets = len(assets_df)
maintenance_assets = (assets_df["Status"] == "Manutencao").sum()
active_assets = (assets_df["Status"] == "Ativo").sum()

col1, col2, col3 = st.columns(3)
col1.metric("Total de equipamentos", total_assets)
col2.metric("Equipamentos em manutencao", maintenance_assets)
col3.metric("Equipamentos ativos", active_assets)

st.markdown("---")

st.subheader("Lista de equipamentos")
st.dataframe(assets_df, use_container_width=True, hide_index=True)

st.markdown("---")

st.subheader("Adicionar novo equipamento")

with st.form("add_asset_form", clear_on_submit=True):
    col_left, col_right = st.columns(2)
    with col_left:
        equipamento = st.text_input("Equipamento", placeholder="Ex: Notebook Lenovo ThinkPad")
        responsavel = st.text_input("Responsavel", placeholder="Ex: Joao Silva")
        status = st.selectbox("Status", ["Ativo", "Manutencao", "Inativo"])
    with col_right:
        ultima_manutencao = st.date_input("Ultima manutencao", value=dt.date.today())
        proxima_manutencao = st.date_input(
            "Proxima manutencao",
            value=dt.date.today() + dt.timedelta(days=90),
        )

    submitted = st.form_submit_button("Adicionar equipamento")
    if submitted:
        if not equipamento.strip() or not responsavel.strip():
            st.error("Preencha equipamento e responsavel.")
        else:
            new_row = pd.DataFrame(
                [
                    {
                        "Equipamento": equipamento.strip(),
                        "Responsavel": responsavel.strip(),
                        "Status": status,
                        "Ultima manutencao": ultima_manutencao,
                        "Proxima manutencao": proxima_manutencao,
                    }
                ]
            )
            st.session_state["assets"] = pd.concat(
                [st.session_state["assets"], new_row],
                ignore_index=True,
            )
            st.success("Equipamento adicionado com sucesso.")
