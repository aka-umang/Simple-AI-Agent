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

full_response=""

for chunks in stream:
  if not chunks.choices: #some server responses may not have choices.
    continue
  
  content=chunks.choices[0].delta.content
  if content:
    print(content, end="", flush=True)
    full_response += content


# ......This is how chunks look like...... 

# ChatCompletionChunk(
#     id="chatcmpl-5UZQH3CCHLIZJGHS7SK4F5SWQ7",
#     choices=[
#         Choice(
#             delta=ChoiceDelta(
#                 audio=None,
#                 content="",
#                 function_call=None,
#                 refusal=None,
#                 role="assistant",
#                 tool_calls=None,
#                 reasoning="Okay",
#             ),
#             index=0,
#             finish_reason=None,
#             logprobs=None,
#         )
#     ],
#     created=1797595979,
#     model="qwen3:4b",
#     object="chat.completion.chunk",
#     moderation=None,
#     obfuscation=None,
#     service_tier=None,
#     system_fingerprint="fp_ollama",
#     usage=None,
# )
