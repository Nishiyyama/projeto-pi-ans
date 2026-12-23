# Sustentabilidade financeira de operadoras de saúde

Análise da Bradesco Saúde e da Porto Seguro Saúde entre 2022 e 2024, com dados públicos da ANS. Feita em Python, com DuckDB para as consultas SQL e Plotly para os gráficos.

## Como rodar

```
pip install -r requirements.txt
python gerar_tabelas.py
jupyter notebook PI.ipynb
```

## Dados

- `data/dados.csv`: valores trimestrais por operadora.
- `data/totais_anuais.csv` e `data/indicadores_anuais.csv`: gerados por `gerar_tabelas.py`.

Os valores trimestrais são acumulados no ano, ou seja, o 2º trimestre já inclui o 1º. Por isso as tabelas anuais usam o 4º trimestre, e não a soma ou a média dos quatro.
