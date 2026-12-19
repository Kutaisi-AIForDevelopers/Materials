from openai import OpenAI
import json


import os
from dotenv import load_dotenv
load_dotenv()


# OpenAI კლიენტის ინიციალიზაცია
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


# 1. Python ფუნქციის შექმნა
def get_weather(city):
    # ამინდის სიმულირებული მონაცემები დემონსტრაციისთვის
    return f"The temperature in {city} is 15°C."


# 2. ხელმისაწვდომი ფუნქციების აღწერა ხელოვნური ინტელექტისთვის
tools = [
    {
        "type": "function",
        "name": "get_weather",
        "description": "Get the weather in a given city",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "Name of the city"
                }
            },
            "required": ["city"],
            "additionalProperties": False
        },
        "strict": True
    }
]


# 3. მომხმარებლისგან შეკითხვის მიღება
question = input("You: ")

# 4. შეკითხვისა და ხელმისაწვდომი ხელსაწყოების გაგზავნა ხელოვნურ ინტელექტთან
response = client.responses.create(
    model="gpt-6-luna",
    input=question,
    tools=tools,
    tool_choice = "auto" # მოდელი ავტომატურად აირჩევს ხელსაწყოს, თუ საჭიროა. "required" ნიშნავს, რომ მოდელი აუცილებლად უნდა გამოიყენოს ხელსაწყო 1 მაინც, "none" ნიშნავს, რომ მოდელი არ გამოიყენებს ხელსაწყოებს.
)

# ფუნქციის შედეგების შენახვა
tool_outputs = []

print(response)


# აქ მოდეილი იძახებს ფუნქციას, თუ საჭიროა. მოდელის პასუხი შეიძლება შეიცავდეს ფუნქციის გამოძახების მოთხოვნას.
# თუ მოდელმა ფუნქცია შეასრულა ესეიგი response.output[0].type == "function_call" და პასუხი შეიცავს ფუნქციის გამოძახების შედეგს.
# თუ მოდელს ფუნქცის გამოძახება არ სჭირდება, მაშინ response.output[0].type == "message" და პასუხი შეიცავს ტექსტურ შეტყობინებას.