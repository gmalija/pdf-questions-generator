import sys
import json
from PySide6.QtWidgets import QApplication

from testsimu import TestSimu

# =========================
# 1. Cargar preguntas
# =========================
with open("IA/questions.json", "r", encoding="utf-8") as f:
    raw_questions = json.load(f)

# =========================
# 2. Adaptar formato
# =========================
questions = []

for q in raw_questions:
    questions.append({
        "pregunta": q["pregunta"],
        "opciones": q["opciones"],
        "respuesta": q["respuesta"],
        "reference": q.get("referencia", "")
    })

# =========================
# 3. Lanzar simulador
# =========================
app = QApplication(sys.argv)
window = TestSimu(questions)
window.show()
sys.exit(app.exec())
