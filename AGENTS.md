## Propósito del repositorio

Copias de seguridad de la configuración de las máquinas, dispositivos y programas que usa su
dueño, para poder restaurarla rápido tras un borrado, una reinstalación o un cambio de equipo.
No es un proyecto de software: los scripts que contiene solo crean o restauran esas copias.

- `hardware/devices`: dispositivos de uso general (tabletas, consolas portátiles...).
- `hardware/machines`: máquinas de un solo propósito (impresoras 3D, CNC, grabadoras láser).
- `software`: configuración y ajustes de programas de escritorio.

Cada carpeta lleva un `README.md` según `docs/README_TEMPLATE.md`, que explica qué se guarda,
dónde va en el sistema real y cómo se restaura. Actualízalo cuando cambie la copia.

## Conjunto de caracteres: sin caracteres que se parezcan a otros

Escribe el código fuente, los comentarios, la documentación y los mensajes de commit con
puntuación ASCII simple. No uses caracteres que parezcan ASCII pero no lo son: rompen la
búsqueda, grep y copiar y pegar, y esconden errores (un signo de multiplicación pegado donde se
quería una x no es una x). Esta sección los enumera a propósito por punto de código para que
siga siendo ASCII ella misma.

| No usar | Usar en su lugar |
| --- | --- |
| U+00D7 signo de multiplicación (parece x, U+0078) | x |
| U+00A7 signo de sección (como en una referencia cruzada a la sección 7) | # (como en #7), o la palabra sección |
| U+2013 en dash, U+2014 em dash, U+2212 signo menos | - o  -  |
| U+2026 puntos suspensivos | ... |
| U+2190..U+21FF flechas (derecha, izquierda, doble), signos de comparación U+2265 / U+2264 | ->, <-, <->, =>, >=, <= |
| U+201C/U+201D/U+2018/U+2019 comillas rizadas, U+00AB/U+00BB/U+2039/U+203A comillas angulares | " y ' |
| U+FF01..U+FF5E ASCII de ancho completo (signos de exclamación, dos puntos, interrogación, etc. de ancho completo) | la forma ASCII simple |
| U+00A0 espacio de no separación, U+200B espacio de ancho cero, U+FEFF BOM a mitad del fichero | un espacio normal, o nada |
| U+00B7 punto medio, U+2022 viñeta | -, * |
| U+2500..U+257F dibujo de cajas, y triángulos U+25B2/U+25BC/U+25C0/U+25B6 usados como flechas | `-`, `\|`, `+`, `+--`, `v`/`^`/`<`/`>` |
| U+00B0 signo de grado | deg (por ejemplo 25 degC) |

Reglas prácticas:

- El contenido genuino está bien y no se debe eliminar: letras acentuadas en castellano u otros
  idiomas, los signos de apertura (U+00BF, U+00A1), el símbolo del euro, emoji, letras griegas,
  y símbolos de unidades/matemáticas usados como texto real (grado U+00B0, más-menos U+00B1,
  superíndices, los signos de comparación y de conjuntos, etc.), y glifos intencionales de la UI
  (iconos de play/stop, estrellas) en los front-ends de las apps.
- Esto trata del texto que escribimos. El contenido copiado literalmente de una fuente externa
  son datos genuinos, no algo que debamos "arreglar": cadenas de firmware, volcados capturados,
  fuentes decompiladas y ficheros de datos de fabricante/dispositivo. Deja que los ficheros
  autogenerados (por ejemplo un CHANGELOG generado desde los mensajes de commit) se regeneren
  limpios bajo esta regla, en vez de editarlos a mano.
- Si un literal de cadena en el código necesita uno de los caracteres anteriores en tiempo de
  ejecución (por ejemplo, unos puntos suspensivos de un carácter usados para truncar a un ancho
  fijo), conserva su valor y escríbelo como secuencia de escape ("\u2026" en Python, JavaScript
  y C) con un comentario que lo nombre. No lo sustituyas por la versión ASCII: cambia las
  longitudes y la salida.
- No reescribas ficheros con herramientas que cambian los finales de línea (por ejemplo, las
  escrituras en modo texto de Python en Windows convierten LF en CRLF). Comprueba rtk git diff --stat
  para detectar diffs de fichero completo antes de hacer commit.

## Reglas de comandos RTK

Para minimizar el consumo de tokens en cualquier sistema operativo (Windows, macOS, Linux/WSL):

- Invoca siempre `rtk` explícitamente para todas las herramientas soportadas, incluso sin flags:
  - Búsqueda y archivos: `rtk grep`, `rtk find`, `rtk ls`, `rtk diff`, `rtk wc`, `rtk read` (en lugar de `cat`, `head` o `tail`).
  - Git y red: `rtk git` (todos los subcomandos, incluido `git add`), `rtk curl`.
  - Contenedores y runtimes: `rtk docker`, `rtk uv`, `rtk npm`, `rtk npx`, `rtk tsc`, `rtk vitest`, `rtk playwright`.
- No uses bloques heredoc en shell (`cat << 'EOF'`) ni redirecciones (`echo >`) para leer, crear o modificar scripts y archivos temporales. Usa siempre tus herramientas nativas de lectura y escritura de archivos.
- Evita prefijos de variables de entorno inline delante de comandos RTK (por ejemplo, no uses `MSYS_NO_PATHCONV=1 docker ...` ni `REMOTE_DEV=1 npx ...`); ejecuta `rtk docker ...` o `rtk playwright ...` directamente.
- No guardes rutas largas en variables inline para ejecutar un solo comando (por ejemplo, evita `S="/ruta/larga" && $S ...` o `ADB="/ruta/adb.exe" && $ADB ...`); invoca el binario directamente o usa rutas cortas.
- Al encadenar comandos con `&&` o `;`, prefija cada subcomando soportado con `rtk`.
- Dentro de subshells como `wsl -e sh -c "..."`, prefija también los comandos internos con `rtk` cuando esté disponible.
- En comandos que RTK no comprime de forma nativa (`python`, `python3`, `adb`, `wsl`), mantén la salida breve: filtra salidas largas con `| tail -n 40` o `| head -n 40` y haz que los scripts temporales impriman resúmenes compactos en lugar de volcados completos.
