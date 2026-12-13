from Model.books import books
from DAO.Booksdao import BooksDao

class BookService:
    def __init__(self):
        self.dao = BooksDao()

    def Add_book(self,book):
        if book.name.split() == "":
            print("Book name Can't be Empty.")
            return
        if book.price < 0:
            print("Book Price can't be negative")
            return
        if book.disc.split() == "":
            print("Book Discription Can't be skipped")
            return
        else:
            self.dao.Add_Book(book)
            print("Book Add Successfully")
            return

    def display(self):
        books = self.dao.Display()
        for book in books:
            print()
            print("Book Name        :",book.name)
            print("Book Price       :",book.price)
            print("Book Discription :",book.disc)
            print("======================================")
        print()

    def Search(self,book_id):
        book = self.dao.Search(book_id)
        if book:
            print()
            print("Book Name        :",book.name)
            print("Book Price       :",book.price)
            print("Book Discription :",book.disc)
            print("======================================")
            print()

    def Issue(self,book_id,std_id):
        self.dao.Issue(std_id,book_id)
        print("Done")
        return

    def Return(self,book_id,Std_id):
        row = self.dao.Return(Std_id,book_id)
        if row:
            print("Done")
            return
        else:
            print("Record Not found")
            return

