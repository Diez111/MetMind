---
tipo: inicio
actualizado: 2026-01-01
tags: [inicio, dashboard]
---
# Inicio

> [!tip] Cuatro árboles
> **Facultad** (`Materias/<año>/<materia>/`), **Trabajo** (`<área>/`), **Vida** (diario, semanal y
> salud) y **Economía** (patrimonio, activos y planes con fecha). Cada uno tiene una sola puerta de
> entrada. No hay carpetas paralelas ni una carpeta «MOC».
>
> Las reglas completas están en `.metmind/system/CONVENCION.md`. Después de instalar el sistema
> (`scripts/install-system-files.sh`) se leen como `[[CONVENCION]]`.

## Los cuatro árboles

| Árbol | Puerta de entrada | Qué hay |
|---|---|---|
| **Facultad** | [[Facultad/Facultad]] | años, materias, unidades, práctica, repaso |
| **Trabajo** | [[Trabajo/Trabajo]] | áreas, fichas y notas planas |
| **Vida** | [[Vida/Vida]] | diario, cierre semanal y salud |
| **Economía** | [[Economia/Economia]] | patrimonio, activos y planes |

## Lo urgente ahora

<!-- Completá con tus fechas. Esta plantilla no trae datos. -->

| Cuándo | En | Área | Qué | Entrar |
|---|---|---|---|---|
| — | — | — | — | — |

## Facultad

- Índice de años: [[Facultad/Facultad]]
- Una materia: `Facultad/Materias/<N>° Año/<Materia>/<Materia>.md`
- Seis carpetas por materia: `Unidades`, `Practica`, `Repaso`, `Guias`, `Videos`, `Fuentes`.

## Trabajo

- Índice de áreas: [[Trabajo/Trabajo]]
- Un área: `Trabajo/<Área>/<Área>.md`
- Notas planas adentro; la única subcarpeta es `Diagramas/`.

## Vida

- Puerta: [[Vida/Vida]]
- Diario: `Vida/Diario/YYYY-MM-DD.md`
- Semanal: `Vida/Semanal/gggg-Www.md`
- Salud: `Vida/Salud/Salud.md`

## Economía

- Puerta: [[Economia/Economia]]
- Patrimonio: `Economia/Patrimonio.md`
- Activos: `Economia/<Activo>.md`
- Series: `Economia/Datos/`

## Mis materias

```dataview
TABLE anio AS "Año", estado AS "Estado", curso AS "Curso"
FROM "Facultad/Materias"
WHERE tipo = "materia"
SORT anio ASC, file.name ASC
```

## Tareas por fecha

```tasks
not done
sort by due
group by due
limit 40
```

## Estructura del vault

```mermaid
flowchart LR
    I["00-Inicio"] --> P["Plan de estudios"]
    I --> A1["1° Año"]
    I --> A2["2° Año"]
    A1 --> M1["Materia"] --> N["ficha + Unidades · Practica<br/>Repaso · Guias · Videos · Fuentes"]
    A2 --> M1
    I --> D["Vida<br/>Diario · Semanal · Salud"]
    I --> E["Economía<br/>Patrimonio · Activos"]
    I --> T["Trabajo<br/>Áreas"]
```

## Navegación

- [[Facultad/Facultad]] — años y materias
- [[Trabajo/Trabajo]] — áreas y fichas
- [[Vida/Vida]] — diario, semanal y salud
- [[Economia/Economia]] — patrimonio, activos y planes
- `CONVENCION` — las reglas del vault (se instala con `scripts/install-system-files.sh`)
