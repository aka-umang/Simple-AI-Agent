from openai import OpenAI
import os
from dotenv import load_dotenv
import numpy

load_dotenv()

def get_embedding(text):
  response=client.embeddings.create(
    model="nomic-embed-text",
    input=text
  )
  return response.data[0].embedding

def cosine_similarity(A,B):
  dotProduct=numpy.dot(A,B)
  len_of_A=numpy.linalg.norm(A)
  len_of_B=numpy.linalg.norm(B)
  return dotProduct/(len_of_A*len_of_B)

client=OpenAI(
  base_url=os.getenv("BASE_URL"), 
  api_key=os.getenv("API_KEY")  
)


text1="python is a programming language."
text2="python is widely used for AI related projects."
text3="potato is a vegetable"

embedding1=get_embedding(text1)
embedding2=get_embedding(text2)
embedding3=get_embedding(text3)

similarity_1_2=cosine_similarity(embedding1,embedding2)
similarity_1_3=cosine_similarity(embedding1,embedding3)

print(f"similarity between text1 and text2: {similarity_1_2:.2f}")
print(f"similarity between text1 and text3: {similarity_1_3:.2f}")
