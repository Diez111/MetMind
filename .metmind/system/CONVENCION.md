---
tipo: convencion
actualizado: 2026-11-27
tags: [convencion, para-agentes]
---
# Convención del vault — leer antes de escribir

> Este archivo manda. Si sos un agente (o una persona) escribiendo acá: respetá esta estructura.
> El sistema se versiona; los datos viven fuera del repo.

## La estructura es esta

```text
00-Inicio.md                      ← entrada única del vault
.metmind/system/CONVENCION.md     ← este archivo
.metmind/system/AGENTS.md         ← cómo hablar y responder
.metmind/skills/                  ← skills de IA

Facultad/Materias/
    <N>° Año/
        <N>° Año.md               ← índice del año
        <Materia>/
            <Materia>.md          ← PUERTA DE ENTRADA (única) de la materia
            Unidades/             ← una nota por unidad, U<n>-<Tema>.md
            Practica/             ← Practica-*.md, Banco-Examenes.md y Tablero-*.md
            Repaso/               ← Repaso*.md, Resumen.md, Mapa-mental.md, anki.tsv
            Guias/                ← Guia-Ejercicios.md, Guia-*.md, Plan-*.md
            Videos/               ← Videos.md + los .mp4
            Fuentes/              ← Fuentes.md + PDF, PNG, TeX y CSV de respaldo

Trabajo/
    <Área>/
        <Área>.md                 ← ficha y puerta de entrada
        <Tema>/                   ← notas planas del área

Vida/
    Vida.md                       ← puerta de entrada: diario, semanal y salud
    Diario/YYYY-MM-DD.md
    Semanal/gggg-Www.md
    Salud/
        Salud.md
        Metricas.md
        Ejercicio.md · Habitos.md
        Mensual/YYYY-MM.md

Economia/
    Economia.md                   ← puerta de entrada
    Patrimonio.md
    <Activo>.md
    Datos/                        ← series y su ficha
```text

**Prohibido:** crear carpetas nuevas de primer nivel fuera de `Facultad/`, `Trabajo/`, `Vida/` y
`Economia/`, y crear subcarpetas dentro de una materia que no sean las seis de la lista (`Unidades`,
`Practica`, `Repaso`, `Guias`, `Videos`, `Fuentes`). Nada de «MOC», «Templates», «Studio» ni
«Enunciados»: esas carpetas producen material duplicado y links rotos.

## Reglas duras

1. **Una sola puerta de entrada por materia:** `<Materia>.md`, en la raíz de la carpeta de la materia.
   No hay segunda nota «índice» que la duplique.
2. **Todo archivo tiene carpeta.** Nada suelto en la raíz de la materia salvo la ficha.
3. **Nombre de nota sin prefijo de materia.** Va `Fuentes.md`, no `AM1-Fuentes.md`: la carpeta ya lo dice.
4. **Links con ruta completa**: `[[Facultad/Materias/1° Año/Área/Unidades/U8-Tema|U8]]`.
   Dentro de una tabla, el pipe se escapa: `[[...\|U8]]`.
   Si no verificaste que el archivo existe, **no pongas el link**.
5. **Matemática**: `$…$` balanceado en la misma línea, `$$…$$` en líneas propias.
   Nunca un `|` literal dentro de `$…$` en una celda de tabla: usá `\lvert` y `\rvert`.
6. **Soluciones de ejercicios siempre plegadas**, con callout colapsable:

   ```markdown
   > [!success]- Solución
   > desarrollo…
   ```

   Nada de `<details>`. La solución nunca queda a la vista: se resuelve en papel primero.
7. **Flashcards**: `Pregunta::Respuesta`, una por línea. Sin prefijo `#flashcard::` — el parser del
   plugin corta en el primer `::` y deja el frente vacío. El *deck* sale de la carpeta.
8. **Videos**: uno o dos por unidad, con el ID **verificado** contra la API de oEmbed del proveedor.
   Prohibido inventar IDs. La lista completa vive en `Videos/Videos.md`.
9. **Frontmatter uniforme**: `materia`, `anio`, `tipo`, `fecha`, `tags`
   (+ `unidad`, `parcial`, `estado`, `curso` si aplican). El `tipo` se deriva de la carpeta.
10. **No se inventan datos**: ni fechas, ni notas, ni docentes, ni páginas. Si el dato no está, se
    dice que no está.

## Reglas del árbol de trabajo (Trabajo/)

1. **Una ficha por área**: `Trabajo/<Área>/<Área>.md`. Es la puerta de entrada; no se duplica con
   índices paralelos.
2. **Notas planas dentro del área**: no hay subcarpetas por tema, salvo `Diagramas/`.
3. **Frontmatter**: `tipo: trabajo`, `area`, `fecha`, `tags`.
4. **La fuente se cita**: toda nota indica la fuente, la página o el documento que la origina.
5. **Los faltantes se declaran**, con un callout `[!warning]`: lo que no está publicado no se
   completa con estimaciones.
6. **No se inventan números de parte ni especificaciones.** Los que aparecen salen de una fuente real
   y con su página.

## Reglas de privacidad (nuevas y obligatorias)

1. **Ningún dato personal en un archivo versionado.** Salud, dinero, diario, estudio y trabajo van en
   los árboles que `.gitignore` bloquea.
2. **Ninguna ruta absoluta.** Escribí rutas relativas al vault o al repo.
3. **Ningún email, teléfono, DNI, CUIT/CUIL ni nombre de tercero** en el sistema.
4. **Ninguna credencial.** Si una nota necesita una clave, la clave vive en el gestor de secretos y la
   nota solo dice dónde está.
5. **Antes de publicar**, corré `./scripts/scan-sensitive.sh --all`. Si falla, no se publica.

## Notación matemática: lo que MathJax NO entiende

La cátedra puede escribir `sen`, `tg`, `arcsen`. MathJax **no define** esos comandos: los pinta en
rojo como texto suelto y la fórmula queda rota sin ningún aviso.

| Mal (se ve roto) | Bien |
|---|---|
| `\arcsen x` | `\operatorname{arcsen} x` |
| `\sen x` | `\operatorname{sen} x` |
| `\tg x` | `\operatorname{tg} x` |
| `\cotg x` | `\operatorname{cotg} x` |
| `\arctg x` | `\operatorname{arctg} x` |

Los estándar (`\sin`, `\cos`, `\tan`, `\arcsin`, `\ln`, `\log`) sí existen y no necesitan nada.

> [!warning] Cómo se valida de verdad
> Un validador que solo atrapa excepciones **no ve este error**: MathJax no lanza nada, inserta
> `<g data-mml-node="mtext" fill="red">` con el comando literal. La detección correcta es contar
> esos nodos rojos en el SVG.

## Anatomía de una nota de unidad

| Parte | Qué responde |
|---|---|
| Callout `[!abstract]` | qué vas a poder hacer al terminar y qué necesitás antes |
| Idea en una frase | de qué se trata, sin jerga |
| Por qué existe | qué problema resuelve |
| Analogía | con dónde falla la analogía |
| Conceptos mínimos | definiciones con cada símbolo explicado |
| Procedimiento | pasos numerados con el por qué de cada uno |
| Ejemplo resuelto | números concretos |
| Errores típicos | los que cuestan puntos en el examen |
| Chequeo | 2-3 preguntas con respuesta plegada |
| Videos | 2-3 links verificados, con qué mirar |
| Flashcards | `Pregunta::Respuesta` |
| Pie | materia · unidad anterior · siguiente · práctica |

## Cómo se agrega una materia que no está

1. Creá `Facultad/Materias/<N>° Año/<Materia>/` (el año sale del plan de estudios del área).
2. Creá `<Materia>.md` con la anatomía de entrada: «Empezá acá», estado, programa, mapa, régimen,
   errores, índice, Dataview, pendientes.
3. Creá las seis subcarpetas **sólo cuando tengas archivos para poner ahí**.
4. Sumá la fila en el índice del año y en el mapa del plan.

## Por qué existe esto

Tres agentes escribieron al mismo tiempo y produjeron tres estructuras paralelas: `20-MOC`,
`2do-parcial`, `notas`, `Resumen/`, `Studio/`, `Enunciados/`, `Videos/`.
Resultado: material duplicado, links rotos y una nota de entrada por duplicado.
La regla es: **una cosa, en un solo lugar, adentro de la materia y en la carpeta que le toca**.

Volver: [[00-Inicio]]
