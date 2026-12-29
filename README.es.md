# Curador de Escuelas y Cursos del Barrio · ARA 6070

![demo](assets/demo.gif)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

[![CI](https://github.com/allyxzs/ara6070/actions/workflows/ci.yml/badge.svg)](https://github.com/allyxzs/ara6070/actions/workflows/ci.yml)

<img src="assets/logo.svg" width="84" align="right" alt="Curador de Escuelas y Cursos del Barrio logo">

**Organizador de transporte escolar y rutas.** Crystal, local-first, trilingual (EN/PT/ES).

## Qué hace

Organizador de transporte escolar y rutas. La demo es offline y determinística: misma entrada, misma salida, siempre.

- Paradas, horarios de recogida, contacto del conductor y plan B para días de lluvia: rutas organizadas hacen calmas las mañanas escolares para todos.
- Confirma rutas, horarios y personas autorizadas con la escuela y el transporte; la rutina de los niños queda privada en este dispositivo.
- El progreso es información, no presión: una semana de ciudad más lenta es un dato para el plan, y la vida real marca el ritmo antes que cualquier plazo.
- Todo queda en este dispositivo: exporta una copia JSON local bajo tu control; nada sobre tus vecinos, tu casa o ti se envía a ningún lugar.

![Captura de pantalla](assets/print.png)

## Cómo ejecutarlo

Necesitas [Crystal](https://crystal-lang.org/install/) 1.10+ (sin shards, solo stdlib).

```sh
make demo     # deterministic demo
make serve    # web UI + API
make check    # format, specs, demo, chart diff, build
```

Luego abre <http://127.0.0.1:60700> — EN por defecto, PT/ES en el selector (preferencia guardada).

## Ejemplo real (demo determinística)

Entradas (ver `exemplo/entrada.json`):

- **Rutas y paradas de transporte escolar por organizar** = `18.0`
- **Rutas ya organizadas** = `6.0`
- **Rutas revisadas por semana** = `1.0`
- **Semanas hasta el inicio de clases** = `8.0`

Salidas:

- **Rutas que faltan organizar**: `12.0`
- **Necesario por semana**: `1.5`
- **Proyección de rutas listas**: `14.0`
- **Progreso de las rutas (%)**: `33.33`

```console
$ ./bin/ara6070 demo
Neighborhood Schools & Courses Curator
{"agent": "ara6070", "name": "Neighborhood Schools & Courses Curator", "inputs": [18.0, 6.0, 1.0, 8.0], "result": [12.0, 1.5, 14.0, 33.33]}
$ ./bin/ara6070 calculate 18.0 6.0 1.0 8.0 1
```

![Cifra principal por ritmo](assets/grafico.svg)

## API

| Route | Description |
|---|---|
| `GET /` | Trilingual web UI |
| `GET /api/health` | `{"ok":true,"agent":"ara6070","port":60700}` |
| `GET /api/demo` | Deterministic demo as JSON |
| `POST /api/calculate` | `{"a":..,"b":..,"c":..,"d":..,"variant":1}` → result JSON |

## Arquitectura

Programa Crystal único: núcleo de cálculo puro, CLI y `HTTP::Server` de la stdlib ligado solo a `127.0.0.1`. La página trilingüe (EN por defecto, PT, ES, preferencia guardada en `localStorage`) va incrustada en el binario; la misma fórmula corre en el navegador, la CLI y `POST /api/calculate`, y los specs fijan los tres a los mismos números.

## Privacidad

Local y privado: sin cuenta, sin nube, sin telemetría, sin peticiones externas. Tus vecinos, tu casa y tus notas nunca salen de esta máquina; exportar e importar son archivos JSON locales bajo tu control.

## Límites honestos

Herramienta educativa y local: sin cuentas, sin rastreo, nada sale de este dispositivo y ningún dato de vecinos o de tu casa se envía a ningún lugar. No reemplaza a un profesional calificado ni a los servicios de emergencia y no da recomendación personalizada de salud o seguridad. Salud y emergencia son solo educativos: en una emergencia, llama a los servicios de emergencia. Confirma horarios, reglas de matrícula y detalles de transporte con la propia escuela. Confirma rutas, horarios y personas autorizadas con la escuela y el transporte; la rutina de los niños queda privada en este dispositivo.

## Pruebas

`make check` ejecuta `crystal tool format --check`, `crystal spec` (matemática del núcleo con caso verificado a mano, factor de ritmo, validación, límites educativos en los tres idiomas, export/import local, página trilingüe, ejemplo de accesibilidad - enlace de salto, foco visible, aria-live, movimiento reducido, texto alternativo - READMEs enlazados, gráfico determinístico), la demo, un diff del gráfico y una compilación limpia.

## Licencia

MIT © 2026 allyxzs. Parte de la familia ARA (60xx · Barrio, Ciudad y Vida Urbana).
