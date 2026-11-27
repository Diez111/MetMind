# MetMind

**Un vault Markdown con su sistema de reglas y sus skills de IA, separado de los datos.**

Este repo es la plantilla pública de MetMind: la estructura de
carpetas, la convención de escritura, las skills de agente y los controles de seguridad. **No contiene
notas personales, credenciales ni configuración de una máquina concreta.**

La idea es simple: el *sistema* (cómo se organizan y se escriben las notas) se versiona y se comparte;
los *datos* (diario, salud, finanzas, estudios, trabajo) viven fuera del repo, en el vault local.

## Qué hay acá

```text
00-Inicio.md                 portada de la plantilla, sin datos
LICENSE                      GPL-3.0-or-later
NOTICE                       copyright y alcance de la licencia
SECURITY.md                  qué nunca se versiona y cómo recuperarse
CONTRIBUTING.md              reglas para cambios
Facultad/                    árbol de estudio (vacío + guía)
Trabajo/                     árbol laboral (vacío + guía)
Vida/                        diario, semanal y salud (vacíos + guía)
Economia/                    área financiera (vacía + guía)
.metmind/system/             AGENTS.md y CONVENCION.md del sistema
.metmind/skills/             skills de IA listas para usar
.metmind/mcp.json            MCP de ejemplo, sin rutas absolutas
scripts/scan-sensitive.sh    escáner de datos personales y secretos
scripts/check-all.sh         corre todos los controles de la plantilla
scripts/check-*.py           estructura, JSON/YAML y links internos
scripts/install-system-files.sh  copia AGENTS.md y CONVENCION.md a la raíz
.githooks/pre-commit         hook que corre el escáner antes de commitear
.github/workflows/           CI completa: escaneo, estructura, links, lint y paquete
.markdownlint-cli2.jsonc     reglas de Markdown del proyecto
```

## Cómo se usa

1. Copiá el contenido a una carpeta nueva (o usá el repo como *template* de GitHub).
2. Instalá los archivos de sistema en la raíz: `./scripts/install-system-files.sh`. Los copia desde
   `.metmind/system/` y los deja fuera del índice de git. Si tu herramienta trabaja con dotfolders,
   dejalos en `.metmind/system/` y no corras el script.
3. Abrí la carpeta con Obsidian o con MetMind. Obsidian genera su propio `.obsidian/`: no se versiona.
4. Escribí tus notas dentro de `Facultad/`, `Trabajo/`, `Vida/` y `Economia/`.
5. Antes del primer commit, activá el hook y corré todos los controles:

```bash
git config core.hooksPath .githooks
./scripts/check-all.sh
```

## Separación de datos

El `.gitignore` bloquea por defecto:

- `Vida/Diario/`, `Vida/Semanal/` y `Vida/Salud/` (salud y rutina).
- `Economia/` salvo su README (patrimonio, precios, decisiones).
- `Facultad/Materias/` (apuntes, exámenes, PDFs).
- `Trabajo/` salvo su README (material de trabajo).
- `.obsidian/plugins/*/data.json`, `.obsidian/workspace*.json`, `.obsidian/cache/`.
- `.metamind/`, `.obsidian-mcp/`, `.trash/`, `.pi/tasks/`.
- PDFs, videos, audios, `.env`, claves y archivos de sistema.

Un `.gitignore` es una red, no una garantía. El control real es el escáner y la revisión antes de
publicar. Si un dato personal ya entró en un commit, `SECURITY.md` explica cómo sacarlo y rotar lo
que corresponda.

## CI

El workflow `.github/workflows/ci.yml` corre en cada push y pull request:

| Job | Qué verifica |
|---|---|
| `sensitive` | datos personales, rutas y secretos. |
| `structure` | archivos clave, carpetas y que los árboles privados no estén versionados. |
| `config` | JSON y YAML. |
| `links` | wikilinks y links Markdown internos. |
| `markdown` | markdownlint-cli2. |
| `shell` | shellcheck sobre los scripts y el hook. |
| `package` | arma `.tar.gz` y `.zip` de la plantilla y los sube como artefacto. |
| `required` | exige que todos los anteriores hayan pasado. |

Las acciones están pineadas por SHA y el workflow solo tiene `contents: read`.

## Licencia

GPL-3.0-or-later. Es la misma licencia del proyecto MetMind. El texto completo está en `LICENSE` y
el alcance en `NOTICE`.

## Estado

Plantilla inicial. Sin dependencias, sin build, sin telemetría.
