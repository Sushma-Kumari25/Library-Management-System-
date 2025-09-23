# Library Management System using Python

library = []

# Add new book
def add_book():
    book_id = input("Enter Book ID: ")
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")
    available = True  # by default book available hai

    book = {
        "id": book_id,
        "title":title ,
        "author": author,
        "available": available
    }
    library.append(book)
    print(" Book added successfully!\n")

# Display all books
def display_books():
    if not library:
        print(" No books available in library!\n")
        return
    print("\n Books in Library:")
    for book in library:
        status = "Available" if book["available"] else "Issued"
        print(f'ID: {book["id"]}, Title: {book["title"]}, Author: {book["author"]}, Status: {status}')
    print()

# Search book by title
def search_book():
    keyword = input("Enter book title to search: ").lower()
    found = False
    for book in library:
        if keyword in book["title"].lower():
            status = "Available" if book["available"] else "Issued"
            print(f'ID: {book["id"]}, Title: {book["title"]}, Author: {book["author"]}, Status: {status}')
            found = True
    if not found:
        print(" No matching book found!\n")

# Issue book
def issue_book():
    book_id = input("Enter Book ID to issue: ")
    for book in library:
        if book["id"] == book_id:
            if book["available"]:
                book["available"] = False
                print(f' Book "{book["title"]}" issued successfully!\n')
            else:
                print(" Book already issued!\n")
            return
    print("Book not found!\n")

# Return book
def return_book():
    book_id = input("Enter Book ID to return: ")
    for book in library:
        if book["id"] == book_id:
            if not book["available"]:
                book["available"] = True
                print(f' Book "{book["title"]}" returned successfully!\n')
            else:
                print(" Book was not issued!\n")
            return
    print(" Book not found!\n")

# Main menu
def menu():
    while True:
        print("=====  Library Management System =====")
        print("1. Add Book")
        print("2. Display Books")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            display_books()
        elif choice == "3":
            search_book()

        elif choice == "4":
            issue_book()
        elif choice == "5":
            return_book()
        elif choice == "6":
            print("Exiting... Thank you!")
            break
        else:
            print(" Invalid choice! Try again.\n")


menu()
