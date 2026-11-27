# Vida

Este árbol guarda diario, cierre semanal y salud. **No se versiona**: `Vida/Diario/`,
`Vida/Semanal/` y `Vida/Salud/` están bloqueados por `.gitignore` salvo sus `.gitkeep`.

## Estructura

```text
Vida/
    Vida.md
    Diario/YYYY-MM-DD.md
    Semanal/gggg-Www.md
    Salud/
        Salud.md
        Metricas.md
        Ejercicio.md
        Habitos.md
        Mensual/YYYY-MM.md
```text

- `Vida.md` es la puerta de entrada.
- El diario es un registro por día; el semanal se cierra el viernes a la noche.
- En salud **no se inventan datos**: un campo vacío vale más que un número estimado.

## Privacidad

Salud, hábitos, sueño, ánimo y rutina son datos sensibles. No se publican, no se comparten y no se
pegan en un issue. Si necesitás mostrar un caso, usá un ejemplo inventado y decilo.
