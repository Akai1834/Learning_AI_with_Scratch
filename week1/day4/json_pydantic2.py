import os
from pathlib import Path
from random import choices
from dotenv import load_dotenv # type: ignore
from groq import Groq # type: ignore
load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("GROQ_API_KEY set kro phle")
client = Groq(api_key=my_api_key)
model= "openai/gpt-oss-20b"
role='user'
from pydantic import BaseModel # type: ignore


class CustomerDetails(BaseModel):
    name: str
    email: str
    address: str
    issue: str
schema=CustomerDetails.model_json_schema()
response_formate={
    "type": "json_object",
}
system_prompt=f"""
extract the personal details from the given customersdetail strictly based on this schema and give me a json output.

{schema}
"""
message_system={"role": "system",
        "content": system_prompt
}

text="Hii my name is Akash srivastava and i have bought a neck_bandfrom your store and it has stopped working from the first day my gmail is akashsrivastava@gmail.com and my address is varanasi "
prompt=f"""
this is the customer ticket and extract the customer personal details from this
{text}
"""

message={"role": role,
        "content": prompt
}
messages=[message_system, message]
response = client.chat.completions.create(model=model, messages=messages,response_format=response_formate)
answer=response.choices[0].message.content
print(answer)
#how to read
import json
row_json=answer
customer_details = json.loads(row_json)
title = customer_details.get("data")
print(customer_details.get("name"))
print(customer_details.get("email"))
print(customer_details.get("address"))
print(customer_details.get("issue"))