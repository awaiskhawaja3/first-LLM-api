from openai import OpenAI
import os 
from dotenv import load_dotenv
from pprint import pprint

load_dotenv()

client = OpenAI(
    api_key = os.environ.get("GEMINI_API_KEY"),
    base_url = "https://generativelanguage.googleapis.com/v1beta/openai/"
)
messages = [
    {"role": "system", "content": "you are my gym trainer"},
    {"role": "user", "content": "I am 23 years old with height 5'7 and i want to gain weight.Give me complete diet plan for of protein and calories for weigth gain."},
    {"role": "assistant", "content": "this is your diet plan for weight gain."}
]
r = client.chat.completions.create(
    model="gemini-3.1-flash-lite",
    messages=messages,
)
ai_response = r.choices[0].message.content
messages.append({"role": "assistant", "content": ai_response})
print(ai_response)

pprint(messages)
#