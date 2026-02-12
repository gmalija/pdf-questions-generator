import os
import json
from google import genai

# =========================
# 1. Cliente Gemini
# =========================
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

if not os.getenv("GEMINI_API_KEY"):
    raise RuntimeError("❌ Variable de entorno GEMINI_API_KEY no definida")

# =========================
# 2. Leer el texto del PDF ya extraído
# =========================
with open("../outputs/text-to-analyze.txt", "r", encoding="utf-8") as f:
    source_text = f.read()

# =========================
# 3. Prompt muy controlado
# =========================
prompt = f"""
Crea un test de 10 preguntas tipo oposición a partir del texto siguiente.

REGLAS:
- Cada pregunta debe tener exactamente 4 opciones
- Solo UNA opción correcta
- Preguntas conceptuales (no copiar frases literales)
- Indica claramente la respuesta correcta
- Incluye una referencia breve (artículo o concepto)

DEVUELVE ÚNICAMENTE JSON VÁLIDO con este formato exacto:

[
  {{
    "pregunta": "...",
    "opciones": ["A", "B", "C", "D"],
    "respuesta": "A",
    "referencia": "Artículo X"
  }}
]

TEXTO:
{source_text}
"""

# =========================
# 4. Llamada a Gemini
# =========================
response = client.models.generate_content(
    model="gemini-2.5-flash-lite",
    contents=prompt
)

# =========================
# 5. Guardar salida cruda (debug)
# =========================
with open("../outputs/raw_output.txt", "w", encoding="utf-8") as f:
    f.write(response.text)

# =========================
# 6. Limpiar posible Markdown ```json
# =========================
clean_text = response.text.strip()

if clean_text.startswith("```"):
    parts = clean_text.split("```")
    if len(parts) >= 2:
        clean_text = parts[1]
        if clean_text.lstrip().startswith("json"):
            clean_text = clean_text.lstrip()[4:]

clean_text = clean_text.strip()

# =========================
# 7. Parsear JSON y guardar preguntas
# =========================
try:
    questions = json.loads(clean_text)

    with open("../outputs/questions.json", "w", encoding="utf-8") as f:
        json.dump(questions, f, ensure_ascii=False, indent=2)

    print("✅ Preguntas generadas correctamente en questions.json")

except Exception as e:
    print("❌ Error parseando JSON:", e)
    print("👉 Revisa el archivo raw_output.txt para depuración")
