from openai import OpenAI
from dotenv import load_dotenv


load_dotenv()


client = OpenAI()

for m in client.models.list():
    print(m.id)