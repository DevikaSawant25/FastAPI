from fastapi import Body, FastAPI #create all the dependancies of fastapi

app = FastAPI()

BOOKS = [
    {'title': 'title one', 'author': 'author 1 ', 'category': 'science'},
    {'title': 'title two', 'author': 'author 2 ', 'category': 'math'},
    {'title': 'title three', 'author': 'author 3 ', 'category': 'english'},
    {'title': 'title four', 'author': 'author 4 ', 'category': 'ss'},
    {'title': 'title five', 'author': 'author 5 ', 'category': 'geography'},
    {'title': 'title six', 'author': 'author 6 ', 'category': 'hindi'},


]
#GET REQUEST
@app.get("/")
async def first_api():
    return BOOKS


#static 
@app.get("/books/{book_title}")
async def read_book(book_title: str):
    for book in BOOKS:
        if book.get('title').casefold() == book_title.casefold():
            return book

@app.get("/books/")
async def read_category_by_query(category: str):
    books_to_return = []
    for book in BOOKS:
        if book.get('category').casefold() == category.casefold():
            books_to_return.append(book)
    return books_to_return       

@app.get("/books/{book_author}/")    
async def read_author_category_by_query(book_author: str, category: str):
    books_to_return = []
    for book in BOOKS:
        if book.get('author').casefold() == book_author.casefold() and \
            book.get('category').casefold() == category.casefold():
            books_to_return.append(book)
    return books_to_return             

#POST REQUEST 
@app.post("/books/create_book")
async def create_book(new_book=Body()):
    BOOKS.append(new_book)


#PUT REQUEST
@app.put("/books/update_book")
async def update_book(updated_book = Body()):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == updated_book.get('title').casefold():
            BOOKS[i] = updated_book

#DELETE REQUEST
@app.delete("/books/delete_books/{book_title}")
async def delete_book(book_title : str):
    for i in range(len(BOOKS)):
        if BOOKS [i].get('title').casefold() == book_title.casefold():
            BOOKS.pop(i)
            break


#FastAPI Assignment
# Create a new API Endpoint that can fetch all books 
# from a specific author using either Path Parameters or Query Parameters. 


@app.get("/books/{author_books}")
async def author_books(author_books : str, category: str):
    books_to_return = []
    for book in BOOKS:
        if book.get('author').casefold() == author_books.casefold() and \
            book.get('category').casefold() == category.casefold():
            books_to_return.append(book)
    return books_to_return 


 
