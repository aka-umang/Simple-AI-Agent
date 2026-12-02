from openai import OpenAI
import requests

client=OpenAI(
  base_url="https://api.openai.com/v1",
  api_key="YOUR_API_KEY"
)

res