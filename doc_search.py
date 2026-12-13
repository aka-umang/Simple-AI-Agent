import os
import numpy
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client=OpenAI(
  base_url=os.getenv("BASE_URL"),
  api_key=os.getenv("API_KEY")
)

KB_FOLDER_NAME=os.getenv("KB_FOLDER")
EMBED_MODEL=os.getenv("EMBED_MODEL")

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

#step-1: load documents..
def load_documents(folder=KB_FOLDER_NAME):
  documents=[]

  for name in sorted(os.listdir(folder)):
    
    if not name.endswith(".txt"):
      continue
  
    #construct path dynamically
    path=os.path.join(folder,name)

    with open(path,"r",encoding="utf-8") as f:
      documents.append(
        {
          "source":name,
          "text":f.read()
        }
      )

  return documents

#step-2: adding embeddings of each doc of documents in documents..
def adding_embeddings(documents):
  for doc in documents:
    vector=get_embedding(doc["text"])
    doc["vector"]=vector

  return documents

#step-3: find top-k document to user query
def search(documents,user_query,top_k=3):
  vector_query=get_embedding(user_query)
  results=[]

  for doc in documents:
    A=doc["vector"]
    B=vector_query
    score=cosine_similarity(A,B)

    results.append(
      {
        "score":float(score),
        "name":doc["source"],
        "text":doc["text"],
        "size":len(doc["text"])
      }
    )
  results.sort(key=lambda x:x["score"], reverse=True)
  return results[:top_k]

#step-4: testing
def testing(documents,user_query,top_k=3):
  print(f"\n User_query: {user_query}\n")

  result=search(documents,user_query,top_k)

  for r in result:
    print(f"SCORE:{r["score"]:.2f} - FILE_NAME:{r["name"]} - SIZE:{r["size"]} characters")


#Lets start testing now
documents=load_documents()
documents=adding_embeddings(documents)

print(f"we have embedded {len(documents)} documents.\n")

user_query="how many days i will get leave for maternity leave?"

testing(documents,user_query,3)