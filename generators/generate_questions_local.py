import subprocess
import json
import re

MODEL = "llama3:latest"

print("🧠 Usando modelo:", MODEL)

with open("../outputs/text-to-analyze.txt", "r", encoding="utf-8") as f:
    full_text = f.read()

# ⚠️ DEBUG: limitar tamaño al principio
full_text = full_text[:2000]

prompt = f"""
Genera preguntas tipo test de oposición a partir del texto.

REGLAS:
- 5 preguntas
- 4 opciones
- solo una correcta
- preguntas conceptuales
- devuelve SOLO JSON válido
- NO añadas texto antes ni después del JSON

FORMATO:
[
  {{
    "pregunta": "...",
    "opciones": ["A", "B", "C", "D"],
    "respuesta": "A",
    "referencia": "Artículo X"
  }}
]

TEXTO:
{full_text}
"""

print("🚀 Lanzando generación local (esto puede tardar un poco)...\n")

result = subprocess.run(
    ["ollama", "run", MODEL],
    input=prompt,
    text=True,
    capture_output=True
)

raw = result.stdout or ""

with open("../outputs/raw_local.txt", "w", encoding="utf-8") as f:
    f.write(raw)

print("\n🧪 Procesando salida del modelo...")

# =========================
# 1. Extraer bloque JSON bruto
# =========================
start = raw.find("[")
end = raw.rfind("]")

if start == -1 or end == -1 or end <= start:
    print("❌ No se pudo localizar un bloque JSON")
    print("👉 Revisa raw_local.txt")
    exit(1)

json_block = raw[start:end+1]

# =========================
# 2. Normalizar strings rotos (unir líneas dentro de comillas)
# =========================
def fix_multiline_strings(text: str) -> str:
    fixed_lines = []
    buffer = ""
    inside_string = False

    for line in text.splitlines():
        quote_count = line.count('"')

        if inside_string:
            buffer += " " + line.strip()
            if quote_count % 2 == 1:
                inside_string = False
                fixed_lines.append(buffer)
                buffer = ""
        else:
            if quote_count % 2 == 1:
                inside_string = True
                buffer = line.strip()
            else:
                fixed_lines.append(line)

    if buffer:
        fixed_lines.append(buffer)

    return "\n".join(fixed_lines)

json_block = fix_multiline_strings(json_block)

# =========================
# 3. Parsear JSON
# =========================
try:
    questions = json.loads(json_block)

    with open("../outputs/questions_local.json", "w", encoding="utf-8") as f:
        json.dump(questions, f, ensure_ascii=False, indent=2)

    print("✅ Preguntas locales generadas correctamente")

except Exception as e:
    print("❌ Error parseando JSON:", e)
    print("👉 JSON extraído:")
    print(json_block[:1000])
