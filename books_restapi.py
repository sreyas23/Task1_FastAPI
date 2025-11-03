#So here in REST API, I'm manually handling everything,say all my user's input  that I enter the data in postman 
#{ "title": "Atomic Habits", "author": "James Clear","year": 2018} will be in json format so I need to parse that json data to get title, author and year."""
# where as in FastAPI, it is automatically handling the parsing of input data using Pydantic models.

from flask import Flask, jsonify, request

app = Flask(__name__)

books = [
    {"id": 1, "title": "Atomic Habits", "author": "James Clear", "year": 2018},
    {"id": 2, "title": "Clean Code", "author": "Robert C. Martin", "year": 2008},
    {"id": 3, "title": "The Alchemist", "author": "Paulo Coelho", "year": 1988}
]

@app.route('/')
def home():
    return jsonify({"message": "Welcome to the Books API"})

#Built a REST API which returns list of Books.
@app.route('/books', methods=['GET'])
def get_books():
    return jsonify(books)

#Built a REST API which takes book as input and returns additional details of the book.
@app.route('/books/details', methods=['POST'])
def get_book_details():
    data = request.get_json()
    title = data.get('title')
    author = data.get('author')
    year = data.get('year')
    summary = f"'{title}' by {author}, published in {year}, is a widely appreciated book loved by readers."
    return jsonify({
        "title": title,
        "author": author,
        "year": year,
        "summary": summary
    })

if __name__ == "__main__":
    app.run(debug=True)
