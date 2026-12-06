import os
from pathlib import Path
from dotenv import load_dotenv # type: ignore
from groq import Groq # type: ignore
load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("GROQ_API_KEY set kro phle")
client = Groq(api_key=my_api_key)
model= "openai/gpt-oss-20b"
role='user'
prompt='Do you know about padho with pratyush?'
message=[{"role": role, "content": prompt}]
response = client.chat.completions.create(model=model, messages=message)
print(response)
print(response.choices[0].message.content) 