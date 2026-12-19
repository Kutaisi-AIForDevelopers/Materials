from openai import OpenAI
import json

import os
from dotenv import load_dotenv
load_dotenv()


# OpenAI კლიენტის ინიციალიზაცია
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# 1. Define a list of callable tools for the model
tools = [
    {
        "type": "function",
        "name": "get_product_price",
        "strict": True,
        "description": "Get the price of a product by name.",
        "parameters": {
            "type": "object",
            "properties": {
                "product_name": {
                    "type": "string",
                    "description": "The name of the product",
                },
            },
            "required": ["product_name"],
            "additionalProperties": False,
        },
    },
    {
        "type": "function",
        "name": "get_all_product_prices",
        "strict": True,
        "description": "Get the prices of all products.",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": [],
            "additionalProperties": False,
        },
    },
]


products = [
    {"name": "apple", "price": 1.50},
    {"name": "banana", "price": 0.75},
    {"name": "milk", "price": 3.00},
]


def get_product_price(product_name):
    for product in products:
        if product["name"].casefold() == product_name.strip().casefold():
            return f"{product['name']}: ${product['price']:.2f}"
    return f"Product not found: {product_name}"


def get_all_product_prices():
    result = ""
    for product in products:
        result += f"{product['name']}: ${product['price']:.2f}\n"
    return result.strip()


# Create a running input list we will add to over time
input_list = [{"role": "user", "content": "What are the prices of all products? and also tell me apple price"}]

# 2. Prompt the model with tools defined
response = client.responses.create(
    model="gpt-6-luna",
    tools=tools,
    input=input_list,
)



print(response.model_dump_json(indent=4))

# Save function call outputs for subsequent requests
input_list += response.output

for item in response.output:
    if item.type == "function_call":
        if item.name == "get_product_price":
            # 3. Execute the product price lookup
            product_name = json.loads(item.arguments)["product_name"]
            price = get_product_price(product_name)
        elif item.name == "get_all_product_prices":
            price = get_all_product_prices()
        else:
            continue

        # 4. Provide function call results to the model
        input_list.append(
            {
                "type": "function_call_output",
                "call_id": item.call_id,
                "output": price,
            }
        )

response = client.responses.create(
    model="gpt-6-luna",
    instructions="Answer using the product price returned by the tool.",
    tools=tools,
    input=input_list,
)

# 5. The model should be able to give a response!
print(response.output_text)