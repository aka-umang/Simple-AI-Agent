from Utilities.utilities import log
from datetime import datetime
import requests
import json

def get_current_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def get_city_weather(city):
    url=f"https://wttr.in/{city}?format=3"
    response=requests.get(url,timeout=10)
    response.raise_for_status()  # Raise an exception for HTTP errors
    return response.text
    

def get_user_city():
    url="https://ipwho.is"
    response=requests.get(url,timeout=10)
    response.raise_for_status() 
    return response.json().get("city")
    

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
  },
  {
      "type": "function",
      "function": {
          "name": "get_user_city",
          "description": "Get the user's city based on their IP address",
          "parameters": {"type": "object","properties": {},"required": []}
      }
  }
]

function_name_to_function = {
  "get_current_time": get_current_time,
  "get_city_weather": get_city_weather,
  "get_user_city": get_user_city
}

def run_tool(tool_call):
    function_name = tool_call.function.name
    function_args = {}
    
    try:
      function_to_call = function_name_to_function.get(function_name)
      function_args=  json.loads(tool_call.function.arguments)
      log(f"  ⤷ Tool call requested: {function_name} with arguments: {function_args}")
      function_response = function_to_call(**function_args)
    except Exception as e:
            function_response = f"Error calling function {function_name}: {str(e)}"
    
    log(f"  ⤷ Tool call response: {function_response}")
    
    return function_response