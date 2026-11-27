# Facultad

Este árbol guarda el material de estudio. **No se versiona**: `Facultad/Materias/` está bloqueado por
`.gitignore` porque los apuntes, exámenes y PDFs son datos personales.

## Estructura

```text
Facultad/Materias/
    <N>° Año/
        <N>° Año.md
        <Materia>/
            <Materia>.md
            Unidades/
            Practica/
            Repaso/
            Guias/
            Videos/
            Fuentes/
```text

- Una sola puerta de entrada por materia: `<Materia>.md`.
- Las seis subcarpetas se crean **solo cuando hay archivos para poner ahí**.
- El año sale del plan de estudios del área; no se inventa.
- Las reglas de escritura están en `.metmind/system/CONVENCION.md`.

## Privacidad

No subas a un repo público:

- apuntes con datos de compañeros o docentes,
- exámenes con tu nombre o tu legajo,
- PDFs con copyright,
- capturas con rutas o cuentas.
