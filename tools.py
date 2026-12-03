from datetime import datetime
import requests

def get_current_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def get_city_weather(city):
    url=f"https://wttr.in/{city}?format=3"
    response=requests.get(url,timeout=10)
    if response.status_code==200:
        return response.text
    else:
        return f"Could not fetch weather for {city}. Please try again later."

TOOLS=[
  {
    "type": "function",
    "function":{
      "name": "get_current_time",
      "description": "Get the current time",
      "parameters": {"type": "object", "properties": {}, "required": []}
    },
  },
  {
    "type": "function",
    "function":{
      "name": "get_city_weather",
      "description": "Get the weather of the city",
      "parameters": {
        "type": "object", 
        "properties": {"city": {"type": "string", "description": "city whose weather is to be fetched"}},
        "required": ["city"]
        }
      }
  }
]

function_name_to_function = {
  "get_current_time": get_current_time,
  "get_city_weather": get_city_weather
}

