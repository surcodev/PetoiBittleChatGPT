# -*- coding: utf-8 -*-
"""Comandos de voz personalizados para Petoi Bittle.

Lee FrasesPersonalizadas.json y busca si lo que dijo el usuario coincide con
una de sus frases. Si coincide, devolvemos el comando directamente y no hace
falta llamar a ChatGPT: es instantaneo, gratis y nunca se equivoca de movimiento.
"""

import json
import os
import re
import unicodedata
from difflib import SequenceMatcher

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Puedes cambiar las rutas con variables de entorno en el .env
CUSTOM_PHRASES_FILE = os.getenv(
    "CUSTOM_PHRASES_FILE", os.path.join(BASE_DIR, "FrasesPersonalizadas.json")
)
COMMANDS_FILE = os.getenv("COMMANDS_FILE", os.path.join(BASE_DIR, "Commands.json"))

# Que tan parecida tiene que ser la frase para que cuente (0 a 1).
MATCH_THRESHOLD = float(os.getenv("CUSTOM_PHRASES_THRESHOLD", "0.82"))


def _normalize(text):
    """Minusculas, sin acentos y sin signos, para comparar sin sorpresas."""
    text = unicodedata.normalize("NFD", text.lower())
    text = "".join(c for c in text if unicodedata.category(c) != "Mn")
    text = re.sub(r"[^a-z0-9ñ ]+", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def load_custom_commands(path=None):
    """Devuelve la lista de comandos personalizados. Lista vacia si no hay archivo."""
    path = path or CUSTOM_PHRASES_FILE
    if not os.path.exists(path):
        print("No encontre %s, sigo solo con ChatGPT." % path)
        return []
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (ValueError, OSError) as err:
        print("No pude leer %s (%s). Sigo solo con ChatGPT." % (path, err))
        return []

    entries = []
    for entry in data.get("comandos", []):
        command = (entry.get("comando") or "").strip()
        phrases = [p for p in entry.get("frases", []) if p and p.strip()]
        if not command or not phrases:
            continue
        entries.append(
            {
                "comando": command,
                "respuesta": entry.get("respuesta", ""),
                "frases": phrases,
                "_normalizadas": [_normalize(p) for p in phrases],
            }
        )
    return entries


def load_commands_text(path=None):
    """Lee Commands.json como texto para pasarselo al modelo."""
    path = path or COMMANDS_FILE
    if not os.path.exists(path):
        print("No encontre %s. El modelo no tendra la lista de comandos." % path)
        return ""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def match_custom_command(user_text, entries, threshold=None):
    """Busca la frase personalizada que mejor encaja con lo que dijo el usuario.

    Devuelve el diccionario del comando, o None si nada encaja lo bastante.
    """
    if not user_text or not entries:
        return None
    threshold = MATCH_THRESHOLD if threshold is None else threshold
    said = _normalize(user_text)
    if not said:
        return None

    best, best_score = None, 0.0
    for entry in entries:
        for phrase in entry["_normalizadas"]:
            if not phrase:
                continue
            # La frase aparece tal cual dentro de lo que dijo: coincidencia segura.
            if phrase in said or said in phrase:
                score = 1.0
            else:
                score = SequenceMatcher(None, said, phrase).ratio()
            if score > best_score:
                best, best_score = entry, score

    if best is not None and best_score >= threshold:
        return best
    return None


if __name__ == "__main__":
    # Prueba rapida sin microfono:  python frases_personalizadas.py "baila para mi"
    import sys

    entries = load_custom_commands()
    print("Cargadas %d frases personalizadas." % len(entries))
    text = " ".join(sys.argv[1:]) or "oye bittle, baila para mi"
    hit = match_custom_command(text, entries)
    if hit:
        print('"%s"  ->  %s   (dice: %s)' % (text, hit["comando"], hit["respuesta"]))
    else:
        print('"%s"  ->  nada, se lo paso a ChatGPT' % text)
