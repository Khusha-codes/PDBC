from Database.Connector import Database
from Model.books import books

class BooksDao:
    def __init__(self):
        dao = Database()
        self.connecton = dao.connnect()
        self.cursor = self.connecton.cursor()

    def Add_Book(self,books):
        query = "Insert into books(B_name,Price,Discription) values(%s,%s,%S)"
        data = (books.name,books.price,books.disc)
        self.cursor.execute(query,data)
        self.connecton.commit()

    def Display(self):
        self.cursor.execute("Select * from Books")
        rows = self.cursor.fetchall()
        lst = []
        for row in rows:
            name = row[1]
            price = row[2]
            disc = row[3]
            book = books(name,price,disc)
            lst.append(book)
        return lst

    def Search(self,book_id):
        self.cursor.execute("Select * from books where Book_ID = %s",(book_id,))
        bk = self.cursor.fetchone()
        if not bk:
            print("Book Not Foud.")
            return
        name = bk[1]
        price = bk[2]
        disc = bk[3]
        book = books(name,price,disc)
        return book

    def Issue(self,std_id,book_id):
        self.cursor.execute("insert into record(Book_id,Student_id,status) values(%s,%s,'Issue')",(book_id,std_id))
        self.connecton.commit()

    def Return(self,std_id,book_id):
        self.cursor.execute("update record set status = 'Return' where Book_id = %s and Student_id = %s",(book_id,std_id))
        row = self.cursor.rowcount()
        return row