import os

from types import SimpleNamespace
from openai import OpenAI
from dotenv import load_dotenv
from tools import TOOLS, run_tool


load_dotenv() 

client=OpenAI(
  base_url=os.getenv("BASE_URL"), 
  api_key=os.getenv("API_KEY") 
)

message=[{"role":"user","content":"what is the name of my city?"}]

stream = client.chat.completions.create(
  model=os.getenv("MODEL_NAME"), 
  messages=message,    
  tools=TOOLS,
  stream=True
)

calls={} #index is key and value is the tool call object
calls_list=[] #list of tool call objects in order of their index given by LLM.

for chunks in stream:
  if not chunks.choices:
    continue
  
  delta=chunks.choices[0].delta

  for tc in delta.tool_calls or []:
    obj=calls.setdefault(tc.index,SimpleNamespace(id=None,function=SimpleNamespace(name="", arguments="")))

    if tc.id:
      obj.id=tc.id

    if tc.function and tc.function.name:
      obj.function.name+=tc.function.name

    if tc.function and tc.function.arguments:
      obj.function.arguments+=tc.function.arguments

for key in sorted(calls):
  calls_list.append(calls[key])



#  tool_calls=[
#         ChatCompletionMessageFunctionToolCall(
#             id="call_ycngd6qz",
#             function=Function(arguments='{"city":"Lucknow"}',
#                               name="get_city_weather"),
#             type="function",
#             index=0,
#         ),
#         ChatCompletionMessageFunctionToolCall(
#             id="call_vj27nk90",
#             function=Function(arguments='{"city":"Delhi"}',       
#                               name="get_city_weather"),
#             type="function",
#             index=1,
#         ),
#     ],