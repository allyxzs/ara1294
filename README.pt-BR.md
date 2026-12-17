<p align="center"><img src="assets/demo.gif" alt="ARA 1294 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1294 logo" width="120"></p>

# ARA 1294 — Simulador de Marketing Local

**Arraste os sliders e veja se a campanha se paga — só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1294/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1294 testa cenários e custos de marketing local. Para cada cenário (orçamento mensal, CPC, taxa de conversão, taxa de fechamento, ticket médio, margem, meses) calcula cliques, leads, vendas, receita, lucro bruto (receita × margem), lucro líquido (bruto − orçamento), ROI, CAC, vendas de break-even, totais do período e série acumulada mensal, além de sensibilidade (CPC +20%, conversão −20%) e ranking por ROI.

- Dashboard vidro cobre: sliders de campanha à esquerda recalculando ao vivo via API, cartões de cenário/sensibilidade à direita
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline, gráfico gerado pelo próprio código

## Interface

![ARA 1294](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar

Sem dependências externas. Python 3, só biblioteca padrão.

```bash
./bin/ara1294 demo            # --lang en|pt|es
./bin/ara1294 simulate exemplo/cenarios.json
./bin/ara1294 grafico assets/grafico.svg
./bin/ara1294 serve           # http://127.0.0.1:12940
make check
```

## Demo determinística

```text
ARA 1294 — Local Marketing Simulator (demo, 2026-12-17)
- Base         clicks 600 leads 48 sales 16.80 revenue 3696.00 net/month 163.20 ROI 10.9% CAC 89.29
- Efficient    clicks 556 leads 67 sales 26.67 revenue 6400.00 net/month 2200.00 ROI 220.0% CAC 37.5
- Aggressive   clicks 938 leads 56 sales 16.88 revenue 3375.00 net/month -1650.00 ROI -55.0% CAC 177.78
Ranking by ROI: Efficient > Base > Aggressive
```

## Exemplo de entrada

Veja [`exemplo/cenarios.json`](exemplo/cenarios.json) — dados fictícios fixos (data de referência 2026-12-17), totalmente offline. `budget` é mensal; taxas e margem são frações em [0,1].

```json
{"scenarios":[{"name":"Base","budget":1500,"cpc":2.5,"conversion_rate":0.08,"close_rate":0.35,"ticket":220,"margin":0.45,"months":3}]}
```

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1294","porta":12940}` |
| GET | `/api/demo` | simulação determinística da demo |
| POST | `/api/simulate` | simula `{"scenarios":[...]}` |

## Testes

```bash
make test
make check   # testes + diff byte a byte do gráfico + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1:12940`, offline, sem telemetria, sem CDN e sem nuvem. Seus números nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com preferência salva em `localStorage`.

## Limites honestos

Isto é uma **simulação**: **não** garante resultado e **não é aconselhamento financeiro**. Campanhas reais variam com sazonalidade, criativo, concorrência e execução; valide com testes reais pequenos e, para decisões financeiras, um profissional qualificado.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
