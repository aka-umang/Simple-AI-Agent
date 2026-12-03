from datetime import datetime

def get_current_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

TOOLS=[
  {
    "type": "function",
    "function":{
      "name": "get_current_time",
      "description": "Get the current time",
      "parameters": {"type": "object", "properties": {}, "required": []}
    },
  }
]

function_name_to_function = {
  "get_current_time": get_current_time
}

