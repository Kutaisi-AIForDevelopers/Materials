from openai import OpenAI

import os
import json
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Functions

products = [
    {"id": 1, "name" : "apple", "price" : 120.0},
    {"id": 2, "name" : "banana", "price" : 80.0},
    {"id": 3, "name" : "orange", "price" : 150.0},
]

def get_product(product_id: int) -> dict:
    for product in products:
        if product["id"] == product_id:
            return product
    return {"error": "Product not found."}


# Tools

tools = [
    {
        "type": "function",
        "name": "get_product",
        "strict": True,
        "description": "Get product details by ID.",
        "parameters": {
            "type": "object",
            "properties": {
                "product_id": {
                    "type": "integer",
                    "description": "The ID of the product to retrieve.",
                },
            },
            "required": ["product_id"],
            "additionalProperties": False,
        },
    },
]


messages = []


while True:
    user_input = input("You: ")
    
    messages.append({"role": "user", "content": user_input})

    response = client.responses.create(
        model="gpt-6-luna",
        input=messages,
        tools=tools,
        tool_choice="auto",
    )

    if response.output[0].type == "function_call":
        function_call = response.output[0]
        messages.extend(response.output)

        arguments = json.loads(function_call.arguments)
        result = get_product(arguments["product_id"])

        messages.append({
            "type": "function_call_output",
            "call_id": function_call.call_id,
            "output": json.dumps(result),
        })
        
        response = client.responses.create(
                model="gpt-6-luna",
                input=messages,
                instructions="You have access to the triggered function results"
            )
        print("Assistant:", response.output_text)
    else:
        messages.append({"role" : "assistant", "content" : response.output_text})
        print("Assistant:", response.output_text)
