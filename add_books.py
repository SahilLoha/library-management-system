from utils import *

def add():
    book_name = input("Enter the Book name: ").lower()
    qty=int(input("enter no of books: "))
    if book_name in books:
        books[book_name]+=qty
    else:
        books[book_name]=qty
       
    print(book_name,"added successfully")
    