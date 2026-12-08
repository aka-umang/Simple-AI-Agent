from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client=OpenAI(
  base_url=os.getenv("BASE_URL"), 
  api_key=os.getenv("API_KEY")  
)

response=client.embeddings.create(
  model="nomic-embed-text",
  input=["I am a good boy","i am a good player"]
)

# print(response)

for i,emb in enumerate(response.data):
  print(f"embedding {i} length:{len(emb.embedding)}")
  print(emb.embedding[:5])

# CreateEmbeddingResponse(
#     data=[
#         Embedding(
#             embedding=[
#                 0.014530559070408344,
#                 0.009795942343771458,
#                 -0.09279011934995651,
#                 -0.02095167525112629,
#                 -0.03226369619369507,
#                 0.051442332565784454,
#                 -0.012114915996789932,
#                 0.011105598881840706,
#             ],
#             index=0,
#             object="embedding",
#         ),
#         Embedding(
#             embedding=[
#                 0.11925516277551651,
#                 0.03549695014953613,
#                 0.0504898726940155,
#                 -0.05176554247736931,
#                 0.05288827046751976,
#                 0.03455660864710808,
#                 0.005729529075324535,
#                 0.008348314091563225,
#                 -0.01809241995215416,
#                 -0.0017747917445376515,
#             ],
#             index=1,
#             object="embedding",
#         ),
#     ],
#     model="nomic-embed-text",
#     object="list",
#     usage=Usage(prompt_tokens=14, total_tokens=14),
# )