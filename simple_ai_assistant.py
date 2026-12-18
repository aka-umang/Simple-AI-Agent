
#standard library import
import os
import json

#third-party library imports
from types import SimpleNamespace
from openai import OpenAI
from dotenv import load_dotenv

#local imports
from tools import TOOLS,run_tool
from Utilities.utilities import log

load_dotenv() # searches for a .env file and loads the env var. from 

def build_tool_call_payload(call_list):
  """convert tool_call_list into dictionary type format lsit which our API expects inside assistant message ,,,,In short, Convert to list of dictionary........."""

  """call_list contains list of python objects so we convert it to dictionary so that model can understand it."""

  payload=[] #list of python dictionary

  for tool_call in call_list:
    tool_call_dict={
      "id":tool_call.id,
      "type":"function",
      "function":{
          "name":tool_call.function.name,
          "arguments":tool_call.function.arguments
      }
    }
    payload.append(tool_call_dict)
  return payload

def stream_chat(message):
  stream = client.chat.completions.create(
          model=os.getenv("MODEL_NAME"),   
          messages=message,
          tools=TOOLS,
          stream=True
        )

  full_response=""
  calls={}
  calls_list=[]
  label_printed=False

  #streaming started
  try:
    for chunks in stream:
        if not chunks.choices:
          continue
    
        delta=chunks.choices[0].delta
    
        #for data streaming in the terminal....
        if delta.content:
          if not label_printed:
            label_printed=True
            print(f"🤖🇦🇮 : ",end="",flush=True)
    
          full_response+=delta.content
          print(delta.content,end="",flush=True)
    
        for tc in delta.tool_calls or []:
          obj=calls.setdefault(tc.index,SimpleNamespace(id=None,function=SimpleNamespace(name="", arguments="")))
    
          if tc.id:
            obj.id=tc.id
    
          if tc.function and tc.function.name:
            obj.function.name+=tc.function.name
    
          if tc.function and tc.function.arguments:
            obj.function.arguments+=tc.function.arguments

  except KeyboardInterrupt:
    print("\n Stopped by you, as you press {ctrl+c}")
    calls={}


  if label_printed:
    print()

  for key in sorted(calls): # list of python object is created in order
    calls_list.append(calls[key])
    
  return full_response,calls_list

client=OpenAI(
  base_url=os.getenv("BASE_URL"), 
  api_key=os.getenv("API_KEY")  
)

message=[]

message.append(
  {
    "role":"system",
    "content": "You are a helpful, humble assistant for Zorvex Technologies employees. "
        "Answer general questions (programming, science, advice) from your own knowledge. "
        "Use get_current_time, get_city_weather and get_user_city only for the current time, the weather, or the user's city. "
        "For ANY question about Zorvex policies, benefits, leave, medical cover, HR, hiring, tech processes, incident reports or travel expenses, "
        "you MUST first call search_knowledge_base. "
        "Answer company questions ONLY from the text that search_knowledge_base returns. Do not use outside knowledge for company facts. "
        "After the answer, cite the source like (leave_policy.txt #3). "
        "If the returned text does not contain the answer, say exactly: I could not find this in the knowledge base. "
        "Keep answers under 100 words."
  }
)

while True:
  print()
  user_input=input("🤗 YOU: ") 
  print()
  
  if user_input.lower() in ["exit", "quit", "bye", "goodbye"]:
    print("\n Exiting the chat. Goodbye!")
    break

  message.append({"role": "user", "content": user_input})
  
  MAX_LIMIT=5 #maximum number of tool calls allowed in a single user query

  #chained tool calling implementation
  for step in range(MAX_LIMIT):
    
    full_response , call_list =stream_chat(message)

    message.append(
      {
        "role":"assistant",
        "content":full_response,
        "tool_calls":build_tool_call_payload(call_list) 
      }
    )
    
    if not call_list:
      break
 
    log(f"Step {step + 1}: Model requested-{len(call_list)} tool calls")

    for tool_call in call_list:
      function_response=run_tool(tool_call) #take python object 
      message.append(
        {
          "role": "tool",
          "tool_call_id":tool_call.id,
          "content": str(function_response)
        }
      )
  else:
    print("Maximum tool call limit reached. Please refine your query.")
    message.append({"role": "assistant", "content": "Maximum tool call limit reached. Please refine your query."})
    continue