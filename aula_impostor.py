"""Tarjetas de vocabulario para recortar y repartir."""
import argparse
import random
from html import escape

BANCOS = {
    "food": ["apple", "bread", "rice", "cheese", "banana", "soup"],
    "school": ["pencil", "desk", "book", "ruler", "chair", "backpack"],
    "animals": ["dog", "cat", "fish", "horse", "rabbit", "bird"],
}

def ronda(palabra, jugadores=8, impostores=1):
    if not palabra.strip() or not 1 <= impostores < jugadores / 2:
        raise ValueError("Usa una palabra y deja a los impostores en minoría.")
    tarjetas = [palabra.strip()] * (jugadores - impostores) + [None] * impostores
    random.shuffle(tarjetas)
    return tarjetas

def pagina(palabras, jugadores=8, impostores=1):
    contenido = """<!doctype html><html lang="en"><meta charset="utf-8">
    <title>Aula Impostor</title><style>
    @page{size:A4;margin:12mm}body{font:16px Arial;color:#123450}
    section{break-before:page;display:grid;grid-template-columns:1fr 1fr}
    article{border:1px dashed #798997;padding:6mm;text-align:center;
    break-inside:avoid;overflow-wrap:anywhere}
    b{display:block;font-size:24px;margin:12px;color:#006962}
    </style><body>"""
    for i, palabra in enumerate(palabras, 1):
        contenido += '<section>'
        for carta in ronda(palabra, jugadores, impostores):
            pista = 'Give a clue. Keep the word secret.' if carta else 'Listen and blend in.'
            contenido += (f'<article>ROUND {i}<b>{escape(carta or "IMPOSTOR")}</b>'
                          f'{pista}</article>')
        contenido += '</section>'
    return contenido + '</body></html>'

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tema", choices=BANCOS, default="food")
    parser.add_argument("--jugadores", type=int, default=8)
    parser.add_argument("--impostores", type=int, default=1)
    parser.add_argument("--salida", default="tarjetas.html")
    args = parser.parse_args()
    try:
        html = pagina(BANCOS[args.tema], args.jugadores, args.impostores)
    except ValueError as error:
        parser.error(str(error))
    with open(args.salida, "x", encoding="utf-8") as archivo:
        archivo.write(html)
