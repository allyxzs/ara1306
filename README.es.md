<p align="center"><img src="assets/demo.gif" alt="ARA 1306 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1306 logo" width="120"></p>

# ARA 1306 — Guía de Patrimonio Cultural

**Historias y rutas guiadas por el patrimonio cultural — solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1306/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1306 · Guia de Patrimônio Cultural — conta histórias e roteiros de patrimônio cultural (família ARA 13xx). Recibe paradas patrimoniales (id, nombre, tema, duración en minutos, historia, accesibilidad, horario, prioridad) y crea un itinerario guiado: elige las paradas que caben en tu presupuesto de tiempo (prioridad por minuto), las ordena por hora de apertura, estima traslado y espera, señala riesgos de accesibilidad y de cierre y escribe, por reglas, el guion de narración de cada parada en inglés, portugués y español.

- Ruta guiada vertical con paradas numeradas unidas por un camino punteado (panel oscuro verde-bronce, tarjetas de cristal, neón puntual)
- Selección por presupuesto de tiempo + programación por horarios de apertura/cierre, estimaciones de traslado y espera
- Alertas de accesibilidad, espera larga, cierre justo y paradas fuera del itinerario
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada; la CLI acepta `--lang en|pt|es`
- CLI + API JSON local, demo determinista sin conexión

## Interfaz

![ARA 1306](assets/print.png)

## Gráfico generado por el propio código

![gráfico](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Python 3, solo biblioteca estándar.

```bash
./bin/ara1306 demo
./bin/ara1306 demo --lang pt --narration
./bin/ara1306 guide exemplo/roteiro.json
./bin/ara1306 grafico assets/grafico.svg
./bin/ara1306 serve   # http://127.0.0.1:13060
make check
```

## Demo determinista

```text
ARA 1306 — Cultural Heritage Guide (demo, 2026-12-17)
1. 09:00-09:25  Bronze Gate      architecture   25 min  full
2. 09:33-09:58  Market Hall      daily life     25 min  full     +8min walk
3. 10:06-10:26  Garden Court     landscape      20 min  partial  +8min walk
4. 10:34-11:09  Tile Workshop    craft          35 min  full     +8min walk
5. 11:17-11:37  Archive House    memory         20 min  limited  +8min walk
5/7 stops · total 157/180 min · visit 125 · transfer 32 · wait 0 · remaining 23 min · 09:00->11:37
Alerts:
  ! Garden Court: partial step-free access.
  ! Archive House: limited accessibility — plan assistance or an alternative viewpoint.
  ! Clock Tower left out: does not fit the 180 min budget.
  ! Old Theatre left out: does not fit the 180 min budget.
```

## Ejemplo de entrada

Mira [`exemplo/roteiro.json`](exemplo/roteiro.json): datos ficticios y fijos (fecha de referencia 2026-12-17), totalmente sin conexión. También se aceptan alias en portugués (`paradas`, `nome`, `tema`, `duracao_min`, `historia`, `acessibilidade`, `horario`).

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1306","porta":13060}` |
| GET | `/api/demo` | itinerario de la demo determinista |
| POST | `/api/guide` | crea el itinerario desde `{"budget_minutes":180,"start_time":"09:00","transfer_minutes":8,"stops":[...]}` |

## Pruebas

```bash
make test
make check   # pruebas + diff del gráfico byte a byte + demo + ejemplo
```

Las pruebas cubren la selección por presupuesto, las reglas de cierre y espera, las alertas, la narración trilingüe, los tres diccionarios de la UI (mismo conjunto de claves EN/PT/ES, selector de idioma) y los tres README enlazándose entre sí.

## Privacidad

Funciona solo en `127.0.0.1:13060`, sin conexión, sin telemetría, sin CDN y sin nube. Tus paradas e historias nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Las historias, horarios y accesibilidad vienen de los datos que aportas; los lugares de la demo son ficticios. El traslado es una estimación fija por tramo, no una ruta real, y la narración se genera con reglas simples a partir de tu texto: no investiga ni verifica hechos patrimoniales. Confirma siempre horarios y accesibilidad con el propio sitio antes de visitarlo.

## Licencia

MIT © 2026 allyxzs. Mira [LICENSE](LICENSE).
