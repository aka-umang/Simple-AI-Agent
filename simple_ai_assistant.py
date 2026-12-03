#v_7 ->tool calling or function calling and its flow,

import json

from openai import OpenAI
from dotenv import load_dotenv
from tools import function_name_to_function,TOOLS

import os

load_dotenv() # searches for a .env file and loads the environment variables from it

client=OpenAI(
  base_url=os.getenv("BASE_URL"), 
  api_key=os.getenv("API_KEY")  
)

message=[]

message.append(
  {
    "role":"system",
    "content":"Act like a very humble agent,answer the questions under 20 words."
  }
)

while True:
  user_input=input("You: ")
  
  if user_input.lower() in ["exit", "quit", "bye", "goodbye"]:
    print("\n Exiting the chat. Goodbye!")
    break

  message.append({"role": "user", "content": user_input})
  
  response = client.chat.completions.create(
    model=os.getenv("MODEL_NAME"),   
    messages=message,
    tools=TOOLS
  )

  msg=response.choices[0].message

  if msg.tool_calls:
    message.append(msg)

    for tool_call in msg.tool_calls:
      function_name = tool_call.function.name
      function_args = json.loads(tool_call.function.arguments or {})
    
      function_to_call = function_name_to_function.get(function_name)

      if function_to_call:
        function_response = function_to_call(**function_args)
        message.append({"role": "tool", "tool_call_id": tool_call.id, "content": str(function_response)})
      else:
        message.append({"role": "assistant", "content": f"Function '{function_name}' not found."})
    
    response = client.chat.completions.create(
      model=os.getenv("MODEL_NAME"),   
      messages=message,
    )
    msg=response.choices[0].message
    
  message.append({"role": "assistant", "content": msg.content})

  print("AI: " + msg.content) 
