# Curador de Escolas e Cursos do Bairro · ARA 6070

![demo](assets/demo.gif)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

[![CI](https://github.com/allyxzs/ara6070/actions/workflows/ci.yml/badge.svg)](https://github.com/allyxzs/ara6070/actions/workflows/ci.yml)

<img src="assets/logo.svg" width="84" align="right" alt="Curador de Escolas e Cursos do Bairro logo">

**Organizador de transporte escolar e rotas.** Crystal, local-first, trilingual (EN/PT/ES).

## O que faz

Organizador de transporte escolar e rotas. A demo é offline e determinística: mesma entrada, mesma saída, sempre.

- Paradas, horários de embarque, contato do motorista e plano B para dias de chuva: rotas organizadas deixam as manhãs escolares calmas para todos.
- Confirme rotas, horários e responsáveis autorizados com a escola e o transporte; a rotina das crianças fica privada neste aparelho.
- Progresso é informação, não pressão: uma semana de cidade mais lenta é dado para o plano, e a vida real dita o ritmo antes de qualquer prazo.
- Tudo fica neste aparelho: exporte um backup JSON local sob seu controle; nada sobre seus vizinhos, sua casa ou você é enviado a lugar nenhum.

![Print da tela](assets/print.png)

## Como rodar

Você precisa de [Crystal](https://crystal-lang.org/install/) 1.10+ (sem shards, só stdlib).

```sh
make demo     # deterministic demo
make serve    # web UI + API
make check    # format, specs, demo, chart diff, build
```

Depois abra <http://127.0.0.1:60700> — EN por padrão, PT/ES no seletor (preferência salva).

## Exemplo real (demo determinística)

Entradas (veja `exemplo/entrada.json`):

- **Rotas e paradas de transporte escolar a organizar** = `18.0`
- **Rotas já organizadas** = `6.0`
- **Rotas revisadas por semana** = `1.0`
- **Semanas até o início das aulas** = `8.0`

Saídas:

- **Rotas que faltam organizar**: `12.0`
- **Necessário por semana**: `1.5`
- **Projeção de rotas prontas**: `14.0`
- **Progresso das rotas (%)**: `33.33`

```console
$ ./bin/ara6070 demo
Neighborhood Schools & Courses Curator
{"agent": "ara6070", "name": "Neighborhood Schools & Courses Curator", "inputs": [18.0, 6.0, 1.0, 8.0], "result": [12.0, 1.5, 14.0, 33.33]}
$ ./bin/ara6070 calculate 18.0 6.0 1.0 8.0 1
```

![Número principal por ritmo](assets/grafico.svg)

## API

| Route | Description |
|---|---|
| `GET /` | Trilingual web UI |
| `GET /api/health` | `{"ok":true,"agent":"ara6070","port":60700}` |
| `GET /api/demo` | Deterministic demo as JSON |
| `POST /api/calculate` | `{"a":..,"b":..,"c":..,"d":..,"variant":1}` → result JSON |

## Arquitetura

Programa Crystal único: núcleo de cálculo puro, CLI e `HTTP::Server` da stdlib ligado só em `127.0.0.1`. A página trilíngue (EN padrão, PT, ES, preferência salva em `localStorage`) vai embutida no binário; a mesma fórmula roda no navegador, na CLI e em `POST /api/calculate`, e os specs prendem os três aos mesmos números.

## Privacidade

Local e privado: sem conta, sem nuvem, sem telemetria, sem requisições externas. Seus vizinhos, sua casa e suas notas nunca saem desta máquina; exportar e importar são arquivos JSON locais sob seu controle.

## Limites honestos

Ferramenta educativa e local: sem contas, sem rastreamento, nada sai deste aparelho e nenhum dado de vizinhos ou da sua casa é enviado a lugar nenhum. Não substitui profissional habilitado nem serviços de emergência e não dá recomendação personalizada de saúde ou segurança. Saúde e emergência são só educativos: em emergência, ligue para os serviços de emergência. Confirme horários, regras de matrícula e detalhes de transporte com a própria escola. Confirme rotas, horários e responsáveis autorizados com a escola e o transporte; a rotina das crianças fica privada neste aparelho.

## Testes

`make check` roda `crystal tool format --check`, `crystal spec` (matemática do núcleo com caso conferido à mão, fator de ritmo, validação, limites educativos nos três idiomas, export/import local, página trilíngue, exemplo de acessibilidade - link de pular, foco visível, aria-live, movimento reduzido, texto alternativo - READMEs linkados, gráfico determinístico), a demo, um diff do gráfico e um build limpo.

## Licença

MIT © 2026 allyxzs. Parte da família ARA (60xx · Bairro, Cidade & Vida Urbana).
