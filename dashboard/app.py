import streamlit as st
import pandas as pd
import duckdb
import os

st.set_page_config(page_title="Dashboard de Vendas - Big Data", layout="wide")

st.title("📊 Pipeline de Big Data - Painel de Indicadores (Camada Gold)")

gold_path = os.path.join("data", "gold", "indicadores_gold.parquet")

if os.path.exists(gold_path):
    # Consulta via DuckDB no arquivo Parquet
    df_gold = duckdb.query(f"SELECT * FROM '{gold_path}'").df()
    
    # Indicadores principais em Cartões
    col1, col2, col3 = st.columns(3)
    col1.metric("Faturamento Total", f"R$ {df_gold['faturamento_total'].sum():,.2f}")
    col2.metric("Ticket Médio Geral", f"R$ {df_gold['ticket_medio'].mean():,.2f}")
    col3.metric("Total de Transações", int(df_gold['total_vendas'].sum()))
    
    st.markdown("---")
    
    # Gráficos de Visualização
    st.subheader("Desempenho por Categoria")
    st.bar_chart(df_gold.set_index(df_gold.columns[0])['faturamento_total'])
    
    st.subheader("Tabela de Dados Trata (Gold)")
    st.dataframe(df_gold)
else:
    st.warning("Execute o pipeline primeiro para gerar os dados da camada Gold!")