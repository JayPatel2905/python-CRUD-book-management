from addbook import add_book
from book import all_books,available_books,unavailable_books
from deletebook import delete_book
from issue_book import issue
from return_book import return_book

def operations(operation):
    if operation=="issue" or operation=="1":
        issue()
    
    elif operation=="add book" or operation=="2":
        add_book()

    elif operation=="all books" or operation=="3":
        all_books()

    elif operation=="available book" or operation=="4":
        available_books()

    elif operation=="unavailable book" or operation=="5":
        unavailable_books()

    elif operation=="delete book" or operation=="6":
        delete_book()

    elif operation=="return book" or operation=="7":
        return_book()
    else:
        print("invali operation")


def method():
    while True:

        print("1) To issue write 'issue' or 1")
        print("2)To add book write 'add book' or 2")
        print("3)To see all books write 'all books' or 3")
        print("4)To check available books write 'available book' or 4")
        print("5)To see issued books write 'unavailable book' or 5")
        print("6)To delete write 'delete book' or 6")
        print("7)To return book write 'return book' or 7")
        print("7)To logout write 'logout' or 8")

        operation=input("enter the process you want to do- ")
        print("\n")
        if operation=="logout" or operation=="8":
            break
        else:
            operations(operation)
method()