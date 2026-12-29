# Neighborhood Schools & Courses Curator · ARA 6070

![demo](assets/demo.gif)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

[![CI](https://github.com/allyxzs/ara6070/actions/workflows/ci.yml/badge.svg)](https://github.com/allyxzs/ara6070/actions/workflows/ci.yml)

<img src="assets/logo.svg" width="84" align="right" alt="Neighborhood Schools & Courses Curator logo">

**School transport and routes organizer.** Crystal, local-first, trilingual (EN/PT/ES).

## What it does

School transport and routes organizer. The demo is offline and deterministic: same input, same output, every time.

- Stops, pickup times, driver contact and a backup plan for rainy days: organized routes make school mornings calm for everyone.
- Confirm routes, times and authorized pickups with the school and transport provider; children's routines stay private on this device.
- Progress is information, not pressure: a slower city week is data for the plan, and real life sets the pace before any deadline.
- Everything stays on this device: export a local JSON backup you control; nothing about your neighbors, your home or you is sent anywhere.

![Screenshot](assets/print.png)

## Run it

You need [Crystal](https://crystal-lang.org/install/) 1.10+ (no shards, stdlib only).

```sh
make demo     # deterministic demo
make serve    # web UI + API
make check    # format, specs, demo, chart diff, build
```

Then open <http://127.0.0.1:60700> — EN by default, PT/ES in the selector (preference saved).

## Real example (deterministic demo)

Inputs (see `exemplo/entrada.json`):

- **School transport routes and stops to organize** = `18.0`
- **Routes already organized** = `6.0`
- **Routes reviewed per week** = `1.0`
- **Weeks before classes start** = `8.0`

Outputs:

- **Routes still to organize**: `12.0`
- **Needed per week**: `1.5`
- **Projected routes ready**: `14.0`
- **Route progress (%)**: `33.33`

```console
$ ./bin/ara6070 demo
Neighborhood Schools & Courses Curator
{"agent": "ara6070", "name": "Neighborhood Schools & Courses Curator", "inputs": [18.0, 6.0, 1.0, 8.0], "result": [12.0, 1.5, 14.0, 33.33]}
$ ./bin/ara6070 calculate 18.0 6.0 1.0 8.0 1
```

![Headline figure by pace](assets/grafico.svg)

## API

| Route | Description |
|---|---|
| `GET /` | Trilingual web UI |
| `GET /api/health` | `{"ok":true,"agent":"ara6070","port":60700}` |
| `GET /api/demo` | Deterministic demo as JSON |
| `POST /api/calculate` | `{"a":..,"b":..,"c":..,"d":..,"variant":1}` → result JSON |

## Architecture

Single Crystal program: pure calculation core, CLI, and a stdlib `HTTP::Server` bound to `127.0.0.1` only. The trilingual page (EN default, PT, ES, preference saved in `localStorage`) is embedded in the binary; the same formula runs in the browser, the CLI and `POST /api/calculate`, and specs pin all three to the same numbers.

## Privacy

Local-first and private: no account, no cloud, no telemetry, no external requests. Your neighbors, home and notes never leave this machine; export and import are local JSON files you control.

## Honest limits

Educational, local-first tool: no accounts, no tracking, nothing leaves this device; no data about neighbors or your home is sent anywhere. It does not replace a qualified professional or emergency services and gives no personalized health or safety recommendation. Health and emergencies are educational only: in an emergency, call the emergency services. Confirm schedules, enrollment rules and transport details with the school itself. Confirm routes, times and authorized pickups with the school and transport provider; children's routines stay private on this device.

## Tests

`make check` runs `crystal tool format --check`, `crystal spec` (core math with a hand-checked case, pace factor, validation, educational limits in the three languages, local export/import, trilingual page, accessibility example - skip link, visible focus, aria-live, reduced motion, alt text - linked READMEs, deterministic chart), the demo, a chart diff and a clean build.

## License

MIT © 2026 allyxzs. Part of the ARA family (60xx · Neighborhood, City & Urban Life).
