import os
import json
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
VECTOR_STORE_FILE=os.getenv("VECTOR_STORE_FILE")

def get_embedding(text):
  response=client.embeddings.create(
    model=EMBED_MODEL,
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

#step-3: take document and return its chunking
#chunking done on \n\n basis
def chunk_document(document):
  chunks=[]
  text=document["text"]

  chunk_id=0
  for part in text.split("\n\n"):
    part=part.strip()
    if part:
      chunks.append(
        {
          "source":document["source"],
          "text":part,
          "chunk_id":chunk_id
        }
      )
    chunk_id=chunk_id+1
  return chunks

#step-2: create chunks of documents and return chunks
def create_chunks():
  documents=load_documents()
  chunks=[]

  for doc in documents:
    chunks.extend(chunk_document(doc))

  return chunks

#step-4: adding embeddings of each chunk of documents in chunks..
def adding_embeddings(chunks):
  for chunk in chunks:
    vector=get_embedding(chunk["text"])
    chunk["vector"]=vector

  return chunks
  documents=load_documents()

#step-5: find top-k document to user query
def search(chunks,user_query,top_k=3):
  vector_query=get_embedding(user_query)
  results=[]

  for chunk in chunks:
    A=chunk["vector"]
    B=vector_query
    score=cosine_similarity(A,B)

    results.append(
      {
        "score":float(score),
        "name":chunk["source"],
        "chunk_id":chunk["chunk_id"],
        "text":chunk["text"],
        "size":len(chunk["text"])
      }
    )
  results.sort(key=lambda x:x["score"], reverse=True)
  return results[:top_k]

#step-6: testing
def testing(chunks,user_query,top_k=3):
  print(f"\n User_query: {user_query}\n")

  result=search(chunks,user_query,top_k)

  for r in result:
    print(f"SCORE: {r["score"]:.2f}, FILE_NAME: {r["name"]}, SIZE: {r["size"]} characters")

#save chunks data as it is to vector_store file
def save_vector_store(chunks):
  with open(VECTOR_STORE_FILE,"w",encoding="utf-8") as f:
    json.dump(chunks,f,indent=4)

#extract data from vector_store file
def load_vector_store():
  with open(VECTOR_STORE_FILE,"r",encoding="utf-8") as f:
    return json.load(f)


#lets test

if os.path.exists(VECTOR_STORE_FILE):
  chunks=load_vector_store()
  print(f"Loaded {len(chunks)} chunks from: {VECTOR_STORE_FILE}")
else:
  chunks=create_chunks()
  chunks=adding_embeddings(chunks)
  save_vector_store(chunks)
  print(f"created and embedded {len(chunks)} chunks and store in: {VECTOR_STORE_FILE}")




print(f"we have embedded {len(chunks)} chunks from KB")
user_query="what are the benefits of maternity leave?"

testing(chunks,user_query,3)