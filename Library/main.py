from Model.books import books
from Service.BookService import BookService

call = BookService()

while True:
    print("""
========== LIBRARY MANAGEMENT ==========

1. Add Book
2. Display All Books
3. Search Book
4. Issue Book
5. Return Book
6. Exit

""")

    n = int(input("Enter Your Choice: "))
    match n:
        case 1:
            name = input("Enter Book Name: ")
            price = input("Enter Book Price: ")
            disc = input("Enter book description")
            if not price.isdigit():
                print("Invailid Price")
            elif price == "":
                print("Enter Price")
            else:
                price = int(price)
                book = books(name,price,disc)
                call.Add_book(book)

        case 2:
            call.display()

        case 3:
            n = input("Enter Book_id: ")
            if not n.isdigit():
                print("Invalid Book_id")
            elif n.split() == "":
                print("Book ID can't be Empty.")
            else:
                n = int(n)
                call.Search(n)

        case 4:
            st_id = input("Enter Student ID: ")
            book_id = input("Enter Book ID: ")
            if st_id.split() == "" or book_id.split() == "" :
                print("Enter valid Student and Book ID.")
            if st_id.isdigit() and book_id.isdigit():
                st_id = int(st_id)
                book_id = int(book_id)
                call.Issue(book_id,st_id)
            else:
                print("Enter valid Student and Book ID.")

        case 5:
            st_id = input("Enter Student ID: ")
            book_id = input("Enter Book ID: ")
            if st_id.split() == "" or book_id.split() == "" :
                print("Enter valid Student and Book ID.")
            if st_id.isdigit() and book_id.isdigit():
                st_id = int(st_id)
                book_id = int(book_id)
                call.Return(book_id,st_id)
            else:
                print("Enter valid Student and Book ID.")

        case 6:
            print("THANK YOU FOR VISITING LIBRARY MANAGEMENT")
            break

        case __:
            print("Invalid choice!! Try Again.")

        
