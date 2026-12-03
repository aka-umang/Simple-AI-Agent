#v_5 ->creation of history, context window problem 

from pyexpat.errors import messages

from openai import OpenAI
from dotenv import load_dotenv
import os #python built-in module to access environment variables

load_dotenv() # searches for a .env file and loads the environment variables from it

client=OpenAI(
  base_url=os.getenv("BASE_URL"), 
  api_key=os.getenv("API_KEY")  
)

message=[]

while True:
  user_input=input("You: ")
  
  if user_input.lower() in ["exit", "quit", "bye", "goodbye"]:
    print("\n Exiting the chat. Goodbye!")
    break

  message.append({"role": "user", "content": user_input})
  
  response = client.chat.completions.create(
    model=os.getenv("MODEL_NAME"),   
    messages=message
  )

  message.append({"role": "assistant", "content": response.choices[0].message.content})

  print("AI: " + response.choices[0].message.content) 
