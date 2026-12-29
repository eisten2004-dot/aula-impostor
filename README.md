# Aula Impostor

Juego de conversación en inglés para grupos de 3 a 40 estudiantes. Una persona da una pista, la siguiente continúa y el grupo intenta descubrir quién improvisa. Funciona sin cuentas, anuncios ni conexión después de descargarlo.

## Jugar sin instalar programas

Descarga [index.html](../../raw/refs/heads/main/index.html) y ábrelo en tu navegador. Si ves el código, guarda el archivo como HTML y ábrelo desde tu carpeta de descargas.

1. Escoge uno de siete temas o pega tu vocabulario separado por comas.
2. Para una clase de ocho, empieza con un impostor. Cada estudiante mira su tarjeta y la oculta antes de pasar el dispositivo.
3. Den una pista en inglés por turno. Voten en voz alta y revelen los roles. Las palabras no se repiten hasta agotar el tema.
4. Si prefieres papel, pulsa **Imprimir tarjetas** antes de iniciar el juego. Puedes guardar el resultado como PDF.

**Reto A2** — Pide dos pistas conectadas con *because*. Para *library*, por ejemplo, “I go there because I like reading.”

## Versión para Python

Abre **ejemplo.html** en tu navegador e imprime en A4. Hay seis rondas de comida para ocho jugadores. Recorta y mezcla cada ronda por separado. Siete estudiantes reciben la misma palabra y uno recibe IMPOSTOR.

Cada estudiante da una pista breve en inglés sin decir la palabra. Para *apple*, por ejemplo, alguien podría decir “It can be green”. El impostor improvisa una pista. El grupo vota y luego el impostor intenta adivinar la palabra.

## Genera otras tarjetas

Con Python 3.10 o superior, ejecuta en esta carpeta

    python aula_impostor.py --tema animals --jugadores 8 --impostores 1 --salida animales.html

Temas disponibles en inglés — food, school y animals. Usa un nombre nuevo para cada archivo. Los impostores deben ser minoría. En grupos grandes una ronda puede ocupar varias hojas.

## Usa la biblioteca

    from aula_impostor import ronda, pagina
    tarjetas = ronda("river", 8, 1)
    html = pagina(["river", "mountain", "lake"])

Cada elemento de la lista de tarjetas contiene una palabra o None para el impostor. La función pagina devuelve texto HTML.

## Participa

Consulta [CONTRIBUTING.md](CONTRIBUTING.md). Ejecuta las pruebas con `python -m unittest`.
