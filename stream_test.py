import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv() 

client=OpenAI(
  base_url=os.getenv("BASE_URL"), 
  api_key=os.getenv("API_KEY")
)

stream = client.chat.completions.create(
  model=os.getenv("MODEL_NAME"),   
  messages=[
      {
        "role":"user",
        "content":"what is API?"
      }
  ],
  stream=True
)

for chunks in stream:
  if not chunks.choices:
    continue
  
  content=chunks.choices[0].delta.content
  if content:
    print(content, end="", flush=True)