# Sistema de MetMind

Estos archivos son el **sistema** del vault: cómo se organiza, cómo se escribe y cómo responde un
agente. No contienen datos del usuario.

| Archivo | Qué manda |
|---|---|
| `AGENTS.md` | cómo hablar: contrato de salida, matemática, notas, skills. |
| `CONVENCION.md` | dónde y cómo escribir: estructura, reglas duras, privacidad. |
| `pii-denylist.local.example` | ejemplo de lista local de nombres a bloquear. |

## Cómo lo lee la herramienta

- Si tu app busca `AGENTS.md` y `CONVENCION.md` en la raíz del vault, copialos ahí:

  ```bash
  cp .metmind/system/AGENTS.md .
  cp .metmind/system/CONVENCION.md .
  ```

- Si tu app acepta dotfolders, dejalos en `.metmind/system/` y apuntá la configuración a esa carpeta.

- Copiarlos o moverlos no cambia su contenido: son los mismos archivos del sistema.

## Privacidad

La lista local `.metmind/system/pii-denylist.local` **no se versiona** y sirve para que el escáner
bloquee nombres propios de tu entorno. Partí del ejemplo:

```bash
cp .metmind/system/pii-denylist.local.example .metmind/system/pii-denylist.local
```text

Cada línea es un patrón literal o una expresión regular. Usá una línea por nombre.
