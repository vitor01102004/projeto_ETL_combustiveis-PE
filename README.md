# Análise de Preços de Combustíveis em Pernambuco (ETL)

Projeto de pipeline ETL feito em Python para extrair dados públicos da ANP (Agência Nacional do Petróleo), tratar os preços de gasolina e etanol nos municípios de Pernambuco, aplicar a regra de paridade dos 70% e carregar o resultado no PostgreSQL para visualização no Power BI.

## Tecnologias utilizadas
* **Python** (Pandas e SQLAlchemy)
* **PostgreSQL** (armazenamento da tabela tratada)
* **Power BI** (criação do dashboard)

## O que o script faz
1. **Extração:** lê o arquivo de preços de combustíveis da ANP (`ca-2026-01.zip`) e filtra apenas os registros de Pernambuco (`PE`).
2. **Transformação:**
   * Seleciona as colunas úteis (`Municipio`, `Bandeira`, `Produto` e `Valor de Venda`).
   * Remove espaços extras nos textos e converte os valores de preço para `float`.
   * Filtra apenas **Gasolina** e **Etanol**.
   * Agrupa os dados em uma tabela pivô calculando o preço médio por município.
   * Aplica a regra dos 70% (`Etanol < 70% da Gasolina`) para indicar qual combustível compensa mais em cada cidade.
3. **Carga:** envia a tabela final (`analise_combustiveis_pe`) direto para o banco de dados PostgreSQL.

## Como rodar o projeto

1. Clone o repositório:
   ```bash
   git clone [https://github.com/vitor01102004/projeto_ETL_combustiveis-PE.git](https://github.com/vitor01102004/projeto_ETL_combustiveis-PE.git)
   cd projeto_ETL_combustiveis-PE
   ```

2. Crie e ative um ambiente virtual e instale as dependências:
   ```bash
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

3. Baixe o arquivo de dados da Série Histórica de Preços de Combustíveis no portal de Dados Abertos da ANP e coloque na pasta do projeto como `ca-2026-01.zip`.

4. No arquivo `etl_combustiveis.py`, altere `SUA_SENHA` na string de conexão para a senha do seu PostgreSQL local (crie antes o banco `portfolio_dados`).

5. Execute o script:
   ```bash
   python etl_combustiveis.py
   ```