# Seguridad

## Alcance

Este repo es público y contiene **solo el sistema**: estructura, convenciones, skills y scripts.
No contiene notas, credenciales, configuración de una máquina ni datos de terceros.

## Qué nunca se versiona

- Datos de salud, diario, hábitos o rutina.
- Patrimonio, posiciones, montos, precios objetivo o decisiones financieras.
- Apuntes, exámenes, PDFs, videos o material de estudio.
- Material de trabajo, manuales, clientes o documentos internos.
- Emails, teléfonos, DNI, CUIT/CUIL, direcciones o nombres de personas.
- Claves de API, tokens, cookies, `.env`, claves privadas o archivos de credenciales.
- Rutas absolutas de una máquina (`/home/<usuario>`, `/Users/<usuario>`).
- `.obsidian/plugins/*/data.json`, `.obsidian/workspace*.json`, `.obsidian/cache/`.
- `.metamind/`, `.obsidian-mcp/`, `.trash/`, `.pi/tasks/`.

## Controles

1. **`.gitignore`** bloquea los árboles de datos y los archivos de estado.
2. **`scripts/scan-sensitive.sh`** busca rutas, emails, documentos, teléfonos, claves y patrones de
   secretos. Se corre a mano, en el hook y en CI.
3. **`scripts/check-all.sh`** corre el escáner, la estructura, JSON/YAML, los links, shellcheck y
   markdownlint en un solo paso.
4. **`.githooks/pre-commit`** frena el commit si el escáner encuentra algo.
5. **CI** corre todos los controles en cada push y pull request.
6. **Revisión humana** antes de publicar: el escáner no entiende de contexto.

## Si se filtró algo

1. No sigas pusheando. Sacá el dato del archivo y commiteá el fix.
2. Si el dato ya está en el remoto, asumí que es público: **rotá la credencial** antes de limpiar.
3. Para reescribir la historia local y remota, usá `git filter-repo` (no `filter-branch`). Coordiná
   con quien tenga clones.
4. En GitHub, abrí un **security advisory privado** desde la pestaña *Security* del repo. No abras un
   issue público con el dato.
5. Si hay una clave expuesta, revocala en el proveedor y revisá el log de uso.

## Reportar una vulnerabilidad

Usá *Security → Advisories → Report a vulnerability* en GitHub. No incluyas datos personales en el
reporte; alcanza con la descripción y los pasos para reproducir.

## Modelo de amenaza

El riesgo principal no es el código: es **mezclar datos personales con el sistema** y publicarlos por
accidente. El segundo riesgo es una credencial commiteada. Este repo no ejecuta código de terceros,
no corre un servidor y no pide permisos en CI más allá de leer el contenido.
