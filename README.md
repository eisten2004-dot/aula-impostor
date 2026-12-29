# Aula Impostor

Generador de tarjetas imprimibles para practicar inglés oral A1–A2. Funciona sin conexión y sin registrar datos de estudiantes.

## Juega hoy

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
