from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
MODEL = "gpt-6-luna"
client = OpenAI()

SYSTEM = """Răspunzi la întrebări despre un curs de Administrarea Rețelelor,
folosind DOAR fragmentele din curs primite.
- Citează sursele în text, de forma [1] sau [2][3].
- Dacă fragmentele nu conțin răspunsul, spune clar asta în loc să ghicești.
- Răspunde în română, concis."""

def format_sources(results):
    parts = []

    for n,r in enumerate(results):
        c = r["chunk"]
        parts.append(
            f'<source id="{n}" page="{c["page"]}" section="{c["section"]}">\n'
            f'{c["text"]}\n'
            f'</source>'
        )
    return "\n\n".join(parts)

def answer(question,results):
    prompt = f"<sources>\n{format_sources(results)}\n</sources>\n\nIntrebare: {question}"

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": prompt}
            ],)
    return response.choices[0].message.content
