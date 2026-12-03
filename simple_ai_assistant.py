#v_9 ->starting of Ai agent journey, chained tool calling implementation 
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
  
  MAX_LIMIT=5 #maximum number of tool calls allowed in a single user query

  #chained tool calling implementation
  for step in range(MAX_LIMIT):
    response = client.chat.completions.create(
        model=os.getenv("MODEL_NAME"),   
        messages=message,
        tools=TOOLS
      )
    
    msg=response.choices[0].message
    message.append(msg)

    if not  msg.tool_calls:
      break

    for tool_call in msg.tool_calls:
      function_name = tool_call.function.name
      function_args = {}

      try:
        function_to_call = function_name_to_function.get(function_name)
        function_args=  json.loads(tool_call.function.arguments)
        function_response = function_to_call(**function_args)
      except Exception as e:
        function_response = f"Error calling function {function_name}: {str(e)}"
      message.append(
        {
          "role": "tool",
          "tool_id":tool_call.id,
          "content": str(function_response)
        }
      )
  else:
    print("Maximum tool call limit reached. Please refine your query.")
    message.append({"role": "assistant", "content": "Maximum tool call limit reached. Please refine your query."})
    continue

  message.append({"role": "assistant", "content": msg.content})
  print(f"AI: {msg.content}")


  