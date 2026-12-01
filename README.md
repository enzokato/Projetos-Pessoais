# 💰 Simulador de Renda Fixa

Simulador em Python que compara quanto você teria em **CDB, LCI/LCA, Tesouro Selic e Poupança**, com aportes mensais e **descontando IR e IOF** como no mundo real.

## Destaques

- **Cada aporte é tributado separadamente** (sistema de lotes), seguindo a tabela regressiva do IR — do jeito que as corretoras calculam.
- **IOF regressivo** para resgates em menos de 30 dias.
- **Regra da poupança**: 0,5% a.m. com Selic acima de 8,5% a.a., ou 70% da Selic caso contrário.
- **Taxa de custódia** do Tesouro Direto configurável.
- Calcula **quanto um CDB precisa pagar para empatar com uma LCI/LCA** isenta no mesmo prazo.
- Exporta CSV e gráficos.

### Tabela de IR usada

| Prazo da aplicação | Alíquota |
|---|---|
| Até 180 dias | 22,5% |
| 181 a 360 dias | 20% |
| 361 a 720 dias | 17,5% |
| Acima de 720 dias | 15% |

LCI, LCA e Poupança são isentas de IR para pessoa física.

## Como usar

```bash
git clone https://github.com/SEU-USUARIO/simulador-renda-fixa.git
cd simulador-renda-fixa
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

```bash
# Padrão: R$ 10.000 iniciais + R$ 1.000/mês por 24 meses
python main.py

# Personalizado: CDB a 110% do CDI, LCI a 92%, CDI de 15% a.a., 36 meses
python main.py --inicial 5000 --aporte 500 --meses 36 --cdi 0.15 --cdb 1.10 --lci 0.92
```

> ⚠️ Atualize `--cdi` para a taxa vigente — o valor padrão é apenas um exemplo.

### Exemplo de saída

```
 Produto                    Investido     Impostos         Líquido   Rentab.
 LCI/LCA 90% do CDI      R$ 33.000,00      R$ 0,00    R$ 39.009,28    18.21%
 CDB 100% do CDI         R$ 33.000,00  R$ 1.203,65    R$ 38.503,32    16.68%
 Tesouro Selic           R$ 33.000,00  R$ 1.184,34    R$ 38.414,83    16.41%
 Poupança                R$ 33.000,00      R$ 0,00    R$ 35.703,55     8.19%
------------------------------------------------------------------------------
 Melhor opção: LCI/LCA 90% do CDI — R$ 3.305,73 a mais que Poupança.
 Para empatar com a LCI/LCA de 90% do CDI neste prazo, um CDB precisaria pagar ~109.1% do CDI.
```

## Estrutura

```
simulador-renda-fixa/
├── simulador/
│   ├── impostos.py       # tabelas de IR e IOF
│   ├── investimentos.py  # produtos e simulação mês a mês
│   └── graficos.py       # gráficos de evolução e comparação
├── tests/                # 17 testes automatizados (pytest)
├── main.py               # interface de linha de comando
└── requirements.txt
```

## Simplificações

Para manter o projeto didático: taxas constantes no período, 1 mês = 30 dias corridos, CDI = Selic e TR = 0.

## Testes

```bash
python -m pytest -v
```

## Tecnologias

Python · pandas · Matplotlib · pytest

## Aviso

Projeto educacional. Não é recomendação de investimento.
