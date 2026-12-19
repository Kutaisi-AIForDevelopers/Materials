# pip install -qU langchain "langchain[openai]"
from langchain.agents import create_agent

from dotenv import load_dotenv
load_dotenv()


books = [
    {"id": 1, "title": "Dune", "author": "Frank Herbert", "genre": "sci-fi", "year": 1965, "rating": 4.6, "in_stock": True},
    {"id": 2, "title": "Neuromancer", "author": "William Gibson", "genre": "sci-fi", "year": 1984, "rating": 4.1, "in_stock": True},
    {"id": 3, "title": "The Hobbit", "author": "J.R.R. Tolkien", "genre": "fantasy", "year": 1937, "rating": 4.7, "in_stock": False},
    {"id": 4, "title": "A Game of Thrones", "author": "George R.R. Martin", "genre": "fantasy", "year": 1996, "rating": 4.5, "in_stock": True},
    {"id": 5, "title": "Pride and Prejudice", "author": "Jane Austen", "genre": "romance", "year": 1813, "rating": 4.4, "in_stock": True},
    {"id": 6, "title": "Gone Girl", "author": "Gillian Flynn", "genre": "thriller", "year": 2012, "rating": 4.1, "in_stock": True},
    {"id": 7, "title": "The Girl with the Dragon Tattoo", "author": "Stieg Larsson", "genre": "thriller", "year": 2005, "rating": 4.2, "in_stock": False},
    {"id": 8, "title": "Sapiens", "author": "Yuval Noah Harari", "genre": "non-fiction", "year": 2011, "rating": 4.4, "in_stock": True},
    {"id": 9, "title": "Clean Code", "author": "Robert C. Martin", "genre": "programming", "year": 2008, "rating": 4.3, "in_stock": True},
    {"id": 10, "title": "The Pragmatic Programmer", "author": "Andrew Hunt", "genre": "programming", "year": 1999, "rating": 4.5, "in_stock": True},
]

def get_all_books():
    """this function gets all the books from the library"""
    return books

def add_book(title: str, author: str, genre: str, year: int, rating: float, in_stock: bool):
    """this function adds a book to the library"""
    new_book = {
        "id": len(books) + 1,
        "title": title,
        "author": author,
        "genre": genre,
        "year": year,
        "rating": rating,
        "in_stock": in_stock
    }
    books.append(new_book)
    return new_book

agent = create_agent(
    model="openai:gpt-6.1-sol",
    tools= [get_all_books, add_book],
    system_prompt="you are the librarian, you have access to the library database and can add books to the library or get all the books from the library. You should answer the user questions based on the library database.",
)

history = []

while True:

    user_input = input("user: ")

    if user_input == "exit":
        break

    history.append({"role" : "user", "content" : user_input})
    
    
    result = agent.invoke(
        {"messages": history}
    )

    history.append({"role" : "assistant", "content" : result["messages"][-1].content_blocks[-1]['text']})

    print(result["messages"][-1].content_blocks[-1]['text'])
    print(books)
    

