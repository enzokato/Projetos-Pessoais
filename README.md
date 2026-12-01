# 📈 Analisador de Ações da B3

Ferramenta em Python que baixa o histórico de preços de ações e calcula as principais **métricas de risco e retorno** usadas no mercado financeiro, gerando uma tabela comparativa e gráficos.

## Funcionalidades

| Métrica | O que mostra |
|---|---|
| **Retorno total / anualizado (CAGR)** | Quanto o ativo rendeu no período e por ano |
| **Volatilidade anualizada** | O quanto o preço oscila (risco) |
| **Índice de Sharpe** | Retorno acima da taxa livre de risco (Selic/CDI) por unidade de risco |
| **Drawdown máximo** | A maior queda do pico ao fundo |
| **VaR 95% (1 dia)** | Perda diária que só é superada em 5% dos dias |
| **Beta** | Sensibilidade do ativo em relação ao Ibovespa |
| **Médias móveis (20/50)** | Tendência de alta ou baixa |

Gráficos gerados: evolução de R$ 100 investidos, drawdown, matriz de correlação e médias móveis do ativo com melhor Sharpe.

## Como usar

```bash
git clone https://github.com/SEU-USUARIO/analisador-acoes.git
cd analisador-acoes
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

```bash
# Ações padrão (PETR4, VALE3, ITUB4, WEGE3) comparadas ao Ibovespa
python main.py

# Escolhendo ativos, período e taxa livre de risco
python main.py BBAS3.SA MGLU3.SA BBDC4.SA --inicio 2021-01-01 --selic 0.15

# Sem internet: dados simulados
python main.py --demo
```

Os resultados (`metricas.csv` e os gráficos `.png`) ficam na pasta `resultados/`.

### Exemplo de saída

```
          Retorno total Retorno a.a. Volatilidade a.a. Sharpe Drawdown máx. VaR 95% (1 dia)  Beta
WEGE3.SA        ...
```

## Estrutura

```
analisador-acoes/
├── analisador/
│   ├── dados.py       # download (yfinance) e dados simulados
│   ├── metricas.py    # cálculos de risco e retorno
│   └── graficos.py    # geração dos gráficos
├── tests/             # testes automatizados (pytest)
├── main.py            # interface de linha de comando
└── requirements.txt
```

## Testes

```bash
python -m pytest -v
```

## Tecnologias

Python · pandas · NumPy · Matplotlib · yfinance · pytest

## Aviso

Projeto educacional. Não é recomendação de investimento. Desempenho passado não garante resultados futuros.
