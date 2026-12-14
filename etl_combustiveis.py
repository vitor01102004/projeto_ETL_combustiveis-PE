import pandas as pd
from sqlalchemy import create_engine

# leitura do arquivo da ANP e filtro para PE
tabela = pd.read_csv("ca-2026-01.zip", sep=";", encoding="latin1")
tabela_pe = tabela[tabela["Estado - Sigla"] == "PE"]

# selecionando apenas as colunas que vou usar
colunas_uteis = ["Municipio", "Bandeira", "Produto", "Valor de Venda"]
tabela_limpa = tabela_pe[colunas_uteis].copy()

# tirando espaços extras e convertendo o preço para float
tabela_limpa["Produto"] = tabela_limpa["Produto"].str.strip()
tabela_limpa["Valor de Venda"] = (
    tabela_limpa["Valor de Venda"].str.replace(",", ".").astype(float)
)

# filtrando só gasolina e etanol
filtro = tabela_limpa["Produto"].str.contains("GASOLINA|ETANOL", na=False)
tabela_final = tabela_limpa[filtro]

# calculando a média de preço por cidade
tabela_cidades = tabela_final.pivot_table(
    index="Municipio",
    columns="Produto",
    values="Valor de Venda",
    aggfunc="mean",
).reset_index()

# regra dos 70% pra ver qual combustível compensa mais
tabela_cidades["Limite 70%"] = tabela_cidades["GASOLINA"] * 0.70
tabela_cidades["Melhor Opção"] = (
    tabela_cidades["ETANOL"] < tabela_cidades["Limite 70%"]
).map({True: "Vale a pena Etanol", False: "Vale a pena Gasolina"})

tabela_cidades = tabela_cidades.round(2)

# jogando a tabela tratada pro PostgreSQL
conexao_banco = "postgresql://postgres:SUA_SENHA@localhost:5432/portfolio_dados"
engine = create_engine(conexao_banco)

tabela_cidades.to_sql(
    name="analise_combustiveis_pe",
    con=engine,
    if_exists="replace",
    index=False,
)

print("ETL concluído! Tabela salva no PostgreSQL.")