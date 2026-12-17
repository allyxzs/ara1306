<p align="center"><img src="assets/demo.gif" alt="ARA 1306 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1306 logo" width="120"></p>

# ARA 1306 — Guia de Patrimônio Cultural

**Histórias e trilhas guiadas pelo patrimônio cultural — só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1306/actions/workflows/ci.yml/badge.svg)

## O que faz

ARA 1306 · Guia de Patrimônio Cultural — conta histórias e roteiros de patrimônio cultural (família ARA 13xx). Ele recebe paradas de patrimônio (id, nome, tema, duração em minutos, história, acessibilidade, horário, prioridade) e monta um roteiro guiado: escolhe as paradas que cabem no orçamento de tempo (prioridade por minuto), ordena pelo horário de abertura, estima deslocamento e espera, sinaliza riscos de acessibilidade e de fechamento e escreve, por regras, o roteiro de narração de cada parada em inglês, português e espanhol.

- Trilha guiada vertical com paradas numeradas ligadas por caminho tracejado (dashboard escuro verde-bronze, cartões de vidro, neon pontual)
- Seleção por orçamento de tempo + agendamento por horários de abertura/fechamento, estimativas de deslocamento e espera
- Alertas de acessibilidade, espera longa, fechamento apertado e paradas fora do roteiro
- Interface trilíngue EN (padrão) / PT / ES com preferência salva; CLI aceita `--lang en|pt|es`
- CLI + API JSON local, demo determinística offline

## Interface

![ARA 1306](assets/print.png)

## Gráfico gerado pelo próprio código

![gráfico](assets/grafico.svg)

## Como rodar

Sem dependências externas. Python 3, só biblioteca padrão.

```bash
./bin/ara1306 demo
./bin/ara1306 demo --lang pt --narration
./bin/ara1306 guide exemplo/roteiro.json
./bin/ara1306 grafico assets/grafico.svg
./bin/ara1306 serve   # http://127.0.0.1:13060
make check
```

## Demo determinística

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

## Exemplo de entrada

Veja [`exemplo/roteiro.json`](exemplo/roteiro.json) — dados fictícios e fixos (data de referência 2026-12-17), totalmente offline. Aliases em português (`paradas`, `nome`, `tema`, `duracao_min`, `historia`, `acessibilidade`, `horario`) também são aceitos.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1306","porta":13060}` |
| GET | `/api/demo` | roteiro da demo determinística |
| POST | `/api/guide` | monta roteiro a partir de `{"budget_minutes":180,"start_time":"09:00","transfer_minutes":8,"stops":[...]}` |

## Testes

```bash
make test
make check   # testes + diff do gráfico byte a byte + demo + exemplo
```

Os testes cobrem seleção por orçamento, regras de fechamento e espera, alertas, narração trilíngue, os três dicionários da UI (mesmo conjunto de chaves EN/PT/ES, seletor de idioma) e os três READMEs se linkando.

## Privacidade

Roda só em `127.0.0.1:13060`, offline, sem telemetria, sem CDN e sem nuvem. Suas paradas e histórias nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Histórias, horários e acessibilidade vêm dos dados que você fornece; os lugares da demo são fictícios. O deslocamento é uma estimativa fixa por trecho, não uma rota real, e a narração é gerada por regras simples a partir do seu texto — ela não pesquisa nem verifica fatos de patrimônio. Confirme sempre horários e acessibilidade com o próprio local antes de visitar.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
