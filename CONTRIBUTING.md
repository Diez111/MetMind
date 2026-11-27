# Contribuir

## Reglas

- Un cambio, un motivo. No mezcles una regla nueva con una reorganización masiva.
- Nada de datos personales, credenciales ni rutas de una máquina. Si tu cambio los necesita para
  reproducir un problema, describí el caso sin el dato.
- Los archivos de sistema (`AGENTS.md`, `CONVENCION.md`) se editan en `.metmind/system/`.
- Las skills se editan en `.metmind/skills/<nombre>/SKILL.md`.
- Corré el escáner antes de abrir el PR:

```bash
./scripts/scan-sensitive.sh --all
```

- Si agregás una carpeta o una regla, actualizá `CONVENCION.md` y el README del área.
- Los links internos se escriben con ruta completa y solo si el archivo existe.

## Pull requests

1. Describí qué regla o estructura cambia y por qué.
2. Mostrá el resultado del escáner.
3. Si el cambio toca el `.gitignore`, explicá qué dato nuevo queda cubierto.

## Licencia

Al contribuir aceptás que tu aporte se distribuya bajo GPL-3.0-or-later.
