"""Gera as tabelas anuais a partir de data/dados.csv.

Os valores trimestrais da ANS são acumulados no ano: o 2T já inclui o 1T.
Por isso o valor anual é o do 4º trimestre, e não a soma ou a média dos quatro.
"""
import pandas as pd

CSV = dict(sep=";", decimal=",")
CHAVES = ["operadora", "ano"]
TOTAIS = [
    "contraprestacoes_efetivas", "despesas_assistenciais",
    "despesas_operacionais_total", "despesas_financeiras", "resultado_liquido",
]
INDICADORES = [
    "sinistralidade", "margem_liquida", "margem_operacional",
    "indice_endividamento", "relacao_passivo_patrimonio",
]

dados = pd.read_csv("data/dados.csv", **CSV)
anual = dados[dados["num_trimestre"].astype(int) == 4].sort_values(CHAVES)

anual[CHAVES + TOTAIS].round(2).to_csv("data/totais_anuais.csv", index=False, **CSV)
anual[CHAVES + INDICADORES].to_csv("data/indicadores_anuais.csv", index=False, **CSV)
print(f"OK: {len(anual)} linhas em cada tabela anual")
