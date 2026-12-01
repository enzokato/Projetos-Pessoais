"""Simulador de Renda Fixa — ponto de entrada (linha de comando).

Exemplos:
    python main.py
    python main.py --inicial 5000 --aporte 500 --meses 36 --cdi 0.15 --cdb 1.10 --lci 0.92
"""

from __future__ import annotations

import argparse
from pathlib import Path

from simulador import graficos
from simulador.investimentos import comparar, criar_produtos, simular, taxa_equivalente_cdb


def brl(valor: float) -> str:
    """Formata no padrão brasileiro: R$ 1.234,56."""
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def ler_argumentos() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Compara investimentos de renda fixa com aportes mensais.")
    p.add_argument("--inicial", type=float, default=10_000, help="Valor inicial (R$)")
    p.add_argument("--aporte", type=float, default=1_000, help="Aporte mensal (R$)")
    p.add_argument("--meses", type=int, default=24, help="Prazo em meses")
    p.add_argument("--cdi", type=float, default=0.149,
                   help="CDI/Selic anual (ex.: 0.149 = 14,9%%). Atualize para o valor vigente.")
    p.add_argument("--cdb", type=float, default=1.00, help="Percentual do CDI pago pelo CDB (1.00 = 100%%)")
    p.add_argument("--lci", type=float, default=0.90, help="Percentual do CDI pago pela LCI/LCA")
    p.add_argument("--custodia", type=float, default=0.002, help="Taxa de custódia anual do Tesouro (0.002 = 0,2%%)")
    p.add_argument("--saida", default="resultados", help="Pasta para gráficos e CSV")
    return p.parse_args()


def main() -> None:
    a = ler_argumentos()
    saida = Path(a.saida)
    produtos = criar_produtos(a.cdi, a.cdb, a.lci, a.custodia)
    tabela, evolucao = comparar(produtos, a.inicial, a.aporte, a.meses)

    print("=" * 78)
    print(" SIMULADOR DE RENDA FIXA")
    print("=" * 78)
    print(f" Valor inicial: {brl(a.inicial)} | Aporte mensal: {brl(a.aporte)} | Prazo: {a.meses} meses")
    print(f" CDI/Selic: {a.cdi:.2%} a.a.")
    print("-" * 78)
    print(f" {'Produto':<22}{'Investido':>14}{'Impostos':>13}{'Líquido':>16}{'Rentab.':>10}")
    for nome, linha in tabela.iterrows():
        print(f" {nome:<22}{brl(linha['Total investido']):>14}{brl(linha['Impostos']):>13}"
              f"{brl(linha['Valor líquido']):>16}{linha['Rentab. líquida']:>10.2%}")
    print("-" * 78)

    melhor, pior = tabela.index[0], tabela.index[-1]
    diferenca = tabela.loc[melhor, "Valor líquido"] - tabela.loc[pior, "Valor líquido"]
    print(f" Melhor opção: {melhor} — {brl(diferenca)} a mais que {pior}.")
    equivalente = taxa_equivalente_cdb(a.lci, a.meses)
    print(f" Para empatar com a LCI/LCA de {a.lci:.0%} do CDI neste prazo, "
          f"um CDB precisaria pagar ~{equivalente:.1%} do CDI.")
    print("=" * 78)

    saida.mkdir(parents=True, exist_ok=True)
    tabela.to_csv(saida / "resumo.csv", float_format="%.2f")
    evolucao.to_csv(saida / "evolucao_mensal.csv", float_format="%.2f")
    investido = simular(produtos[0], a.inicial, a.aporte, a.meses)["investido"]
    graficos.grafico_evolucao(evolucao, investido, saida)
    graficos.grafico_comparativo(tabela, saida)
    print(f"\n Arquivos salvos em '{saida}/': resumo.csv, evolucao_mensal.csv, evolucao.png, comparativo.png")


if __name__ == "__main__":
    main()
