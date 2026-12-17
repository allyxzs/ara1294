<p align="center"><img src="assets/demo.gif" alt="ARA 1294 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1294 logo" width="120"></p>

# ARA 1294 — Simulador de Marketing Local

**Mueve los controles y mira si la campaña se paga sola, solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1294/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1294 prueba escenarios y costos de marketing local. Para cada escenario (presupuesto mensual, CPC, tasa de conversión, tasa de cierre, ticket promedio, margen, meses) calcula clics, leads, ventas, ingresos, beneficio bruto (ingresos × margen), beneficio neto (bruto − presupuesto), ROI, CAC, ventas de equilibrio, totales del período y serie acumulada mensual, además de sensibilidad (CPC +20%, conversión −20%) y ranking por ROI.

- Panel vidrio cobre: controles de campaña a la izquierda recalculando en vivo vía API, tarjetas de escenario/sensibilidad a la derecha
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión, gráfico generado por el propio código

## Interfaz

![ARA 1294](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Python 3, solo biblioteca estándar.

```bash
./bin/ara1294 demo            # --lang en|pt|es
./bin/ara1294 simulate exemplo/cenarios.json
./bin/ara1294 grafico assets/grafico.svg
./bin/ara1294 serve           # http://127.0.0.1:12940
make check
```

## Demo determinista

```text
ARA 1294 — Local Marketing Simulator (demo, 2026-12-17)
- Base         clicks 600 leads 48 sales 16.80 revenue 3696.00 net/month 163.20 ROI 10.9% CAC 89.29
- Efficient    clicks 556 leads 67 sales 26.67 revenue 6400.00 net/month 2200.00 ROI 220.0% CAC 37.5
- Aggressive   clicks 938 leads 56 sales 16.88 revenue 3375.00 net/month -1650.00 ROI -55.0% CAC 177.78
Ranking by ROI: Efficient > Base > Aggressive
```

## Ejemplo de entrada

Mira [`exemplo/cenarios.json`](exemplo/cenarios.json): datos ficticios fijos (fecha de referencia 2026-12-17), totalmente sin conexión. `budget` es mensual; tasas y margen son fracciones en [0,1].

```json
{"scenarios":[{"name":"Base","budget":1500,"cpc":2.5,"conversion_rate":0.08,"close_rate":0.35,"ticket":220,"margin":0.45,"months":3}]}
```

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1294","porta":12940}` |
| GET | `/api/demo` | simulación determinista de la demo |
| POST | `/api/simulate` | simula `{"scenarios":[...]}` |

## Pruebas

```bash
make test
make check   # pruebas + diff byte a byte del gráfico + demo + ejemplo
```

## Privacidad

Funciona solo en `127.0.0.1:12940`, sin conexión, sin telemetría, sin CDN y sin nube. Tus números nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con preferencia guardada en `localStorage`.

## Límites honestos

Esto es una **simulación**: **no** garantiza resultados y **no es asesoramiento financiero**. Las campañas reales varían con estacionalidad, creatividad, competencia y ejecución; valida con pruebas reales pequeñas y, para decisiones financieras, un profesional calificado.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
