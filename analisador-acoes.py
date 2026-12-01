"""Analisador de Ações — ponto de entrada (linha de comando).

Exemplos:
    python main.py PETR4.SA VALE3.SA ITUB4.SA --mercado ^BVSP --inicio 2022-01-01
    python main.py --demo
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

from analisador import graficos
from analisador.dados import baixar_precos, gerar_precos_sinteticos
from analisador.metricas import resumo

TICKERS_PADRAO = ["PETR4.SA", "VALE3.SA", "ITUB4.SA", "WEGE3.SA"]


def ler_argumentos() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Análise de risco e retorno de ações.")
    p.add_argument("tickers", nargs="*", default=TICKERS_PADRAO, help="Tickers (B3 usa sufixo .SA)")
    p.add_argument("--mercado", default="^BVSP", help="Índice de referência para o beta (padrão: Ibovespa)")
    p.add_argument("--inicio", default="2022-01-01", help="Data inicial AAAA-MM-DD")
    p.add_argument("--fim", default=None, help="Data final AAAA-MM-DD (padrão: hoje)")
    p.add_argument("--selic", type=float, default=0.14, help="Taxa livre de risco anual (ex.: 0.14 = 14%%)")
    p.add_argument("--saida", default="resultados", help="Pasta onde salvar gráficos e CSV")
    p.add_argument("--demo", action="store_true", help="Usa dados simulados (não precisa de internet)")
    return p.parse_args()


def formatar(tabela: pd.DataFrame) -> pd.DataFrame:
    exibicao = tabela.copy()
    for col in exibicao.columns:
        if col in ("Sharpe", "Beta"):
            exibicao[col] = exibicao[col].map("{:.2f}".format)
        else:
            exibicao[col] = exibicao[col].map("{:.2%}".format)
    return exibicao


def main() -> None:
    args = ler_argumentos()
    saida = Path(args.saida)

    tickers = list(dict.fromkeys(args.tickers + [args.mercado]))  # inclui o índice sem duplicar
    if args.demo:
        print("Modo demonstração: usando preços simulados.\n")
        precos = gerar_precos_sinteticos(tickers)
    else:
        print(f"Baixando dados de {', '.join(tickers)}...\n")
        precos = baixar_precos(tickers, args.inicio, args.fim)

    tabela = resumo(precos, taxa_livre_risco=args.selic, mercado=args.mercado)

    print(f"Período: {precos.index[0]:%d/%m/%Y} a {precos.index[-1]:%d/%m/%Y} ({len(precos)} pregões)")
    print(f"Taxa livre de risco usada no Sharpe: {args.selic:.2%} a.a.\n")
    print(formatar(tabela).to_string())

    saida.mkdir(parents=True, exist_ok=True)
    tabela.to_csv(saida / "metricas.csv", float_format="%.6f")
    arquivos = [
        graficos.grafico_desempenho(precos, saida),
        graficos.grafico_drawdown(precos, saida),
        graficos.grafico_correlacao(precos, saida),
        graficos.grafico_medias_moveis(precos[tabela.index[0]], saida),  # melhor Sharpe
    ]

    print(f"\nMelhor relação risco/retorno (Sharpe): {tabela.index[0]}")
    print(f"Arquivos salvos em '{saida}/':")
    for arq in [saida / "metricas.csv", *arquivos]:
        print(f"  - {arq.name}")


if __name__ == "__main__":
    main()
