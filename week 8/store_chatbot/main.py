from system_prompt import system_message
from products import PRODUCTS

from langchain.agents import create_agent

from dotenv import load_dotenv
load_dotenv()

def find_product(product_id: str):
    """Find a product by its string ID, such as P004, and return its details."""
    product_id = product_id.strip().upper()
    for product in PRODUCTS:
        if product_id == product["id"]:
            return product
    return "Product not found!"

cart = []

def get_cart():
    "take all the items from the cart"
    full_price = 0
    for cart_item in cart:
        full_price += (cart_item["quantity"] * cart_item["unit_price"])

    return f"cart {cart}. full price is {full_price}"

def add_to_cart(id: str, quantity: int, unit_price: int):
    """Add item to the cart"""
    cart.append({"id" : id, "quantity" : quantity, "unit_price" : unit_price})
    return "Item added"

def remove_from_cart(id : str):
    """Remove item from the cart"""
    for item in cart:
        if item["id"] == id:
            cart.remove(item)
    return "Item removed"

def clear_cart():
    """Clear the cart"""
    cart.clear()
    return "Cart cleared"
    

agent = create_agent(
    model="openai:gpt-6-luna",
    tools=[{"type" : "web_search"}, find_product, get_cart, add_to_cart, remove_from_cart, clear_cart],
    system_prompt=system_message
)


messages = {"messages" : []}

while True:
    user_input = input("User: ")

    messages["messages"].append({"role": "user", "content": user_input})
    
    result = agent.invoke(messages)

    text_part = result["messages"][-1].content_blocks[-1]["text"]

    messages["messages"].append({"role": "assistant", "content": text_part})
    
    print(text_part)
