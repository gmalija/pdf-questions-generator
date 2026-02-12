import json
import re

INPUT_FILE = "../outputs/questions.json"
OUTPUT_FILE = "../outputs/anki_deck.txt"

def clean_option(text: str) -> str:
    """Elimina prefijos tipo A), B., C -, etc."""
    return re.sub(r"^[A-Da-d][\)\.\-:]\s*", "", text).strip()

with open(INPUT_FILE, "r", encoding="utf-8") as f:
    questions = json.load(f)

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    for q in questions:
        pregunta = q["pregunta"]

        opciones = [clean_option(op) for op in q["opciones"]]

        # FRONT: pregunta + opciones (HTML, NO saltos reales)
        front = (
            pregunta + "<br><br>" +
            "<br>".join(f"{chr(65+i)}) {op}" for i, op in enumerate(opciones))
        )

        # BACK: respuesta + referencia
        idx = ord(q["respuesta"].upper()) - 65
        respuesta_texto = opciones[idx]

        back = (
            f"<b>✅ Respuesta correcta:</b> {q['respuesta']}) {respuesta_texto}"
            f"<br><br><b>📘 Referencia:</b><br>{q.get('referencia', '')}"
        )

        # TAB separa Front y Back (MISMA LÍNEA)
        f.write(f"{front}\t{back}\n")

print("✅ Archivo ANKI generado correctamente:", OUTPUT_FILE)