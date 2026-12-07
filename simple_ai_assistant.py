#v_11 ->LLM streaming
# no change in this file ->look stream_test.py and stream_tool_test.py

#standard library import
import os
import json

#third-party library imports
from openai import OpenAI
from dotenv import load_dotenv

#local imports
from tools import TOOLS,run_tool


load_dotenv() # searches for a .env file and loads the environment variables from it

client=OpenAI(
  base_url=os.getenv("BASE_URL"), 
  api_key=os.getenv("API_KEY")  
)

message=[]

message.append(
  {
    "role":"system",
    "content":"You are a helpful AI assistant. Use tools when necessary required,Use them to answer user queries effectively, Anwer within 100 words, If you don't know the answer, just say that you don't know, don't try to make up an answer."
  }
)

while True:
  user_input=input("🤗 YOU: ") 
  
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
    
    log(f"Step {step + 1}: Model requested:{len(msg.tool_calls)} tool calls")

    for tool_call in msg.tool_calls:
      
      function_response=run_tool(tool_call)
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
  print(f"🤖🇦🇮 : {msg.content}")