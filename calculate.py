from anthropic import Anthropic
from dotenv import load_dotenv
from calculator import do_calculate

load_dotenv()

client = Anthropic()

TOOLS = [
  {
    "name": "calculator",
    "description": "perform simple calculator",
    "input_schema": {
       "type": "object",
       "properties": {
          "operation": {
             "type": "string",
             "enum": ["add", "sub", "mul", "div"],
             "description": "operation we want to perform on the operands"
          },
          "operand1": {
            "type": "number",
            "description": "the first operand"
          },
          "operand2": {
            "type": "number",
            "description": "the second operand"
          }
        },
        "required": ["operation", "operand1", "operand2"]
    }
  }
]
     
  

def prompt_claude(prompt):
  messages = [{"role": "user", "content": prompt}]
  

  response = client.messages.create(
    model="claude-haiku-4-5-20251001",
    system="You have aceess to the tool defined in TOOLS. But use it only if required",
    messages=messages,
    max_tokens=400,
    tools=TOOLS
  )
  
  if response.stop_reason == "tool_use":
    tool_use = response.content[-1]
    tool_name = tool_use.name
    tool_input = tool_use.input

    if tool_name == "calculator":
      print("Claude wants to use the calculator tool")
      operation = tool_input["operation"]
      operand1 = tool_input["operand1"]
      operand2 = tool_input["operand2"]
    
      try:
        result = do_calculate(operation, operand1, operand2)
        print("Calculation result is:", result)
      except ValueError as e:
        print(f"Error: {str(e)}")
  elif response.stop_reason == "end_turn":
    print("Claude didn't want to use a tool")
    print("Claude responded with:")
    print(response.content[0].text)

