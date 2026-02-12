from google import genai
from pypdf import PdfReader

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)
"""
response = client.models.generate_content(
    model="gemini-2.5-flash", contents="Explain how AI works in a few words"
)
print(response.text)
"""
reader = PdfReader("example2.pdf")
source_content = ""
for page in reader.pages:
    source_content += page.extract_text() + "\n"


reader = PdfReader("example_test2.pdf")
example_content = ""
for page in reader.pages:
    example_content += page.extract_text() + "\n"

with open("./IA/json_format.txt",encoding="UTF8") as format_file:
    source_format = format_file.read()

response = client.models.generate_content(
    model="gemini-2.5-flash", contents="Using the following content as reference, create a test with 5 questions and answers. Use the format seen in {}\n\nReference Content:\n{}\n\nExample Test Format:\n{}\n\nCreate the test now.".format(source_format,source_content, example_content))

print(response.text)

with open("../outputs/generated_test2.txt","w",encoding="UTF8") as output_file:
    response = output_file.write(response.text)