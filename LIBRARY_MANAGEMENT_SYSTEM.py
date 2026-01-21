books = []

while True:
    print("\n--- Library Management System ---")
    print("1. Add Book")
    print("2. View Books")
    print("3. Remove Book")
    print("4. Search Book")
    print("5. Clear All Books")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        book = input("Enter book name: ").strip().lower()
        if book in books:
            print("Book already exists")
        else:
            books.append(book)
            print("Book added successfully")

    elif choice == "2":
        if not books:
            print("No books available")
        else:
            print("Total books:", len(books))
            for i, book in enumerate(sorted(books), start=1):
                print(i, book.title())

    elif choice == "3":
        book = input("Enter book name to remove: ").strip().lower()
        if book in books:
            books.remove(book)
            print("Book removed successfully")
        else:
            print("Book not found")

    elif choice == "4":
        book = input("Enter book name to search: ").strip().lower()
        if book in books:
            print("Book is available")
        else:
            print("Book not available")

    elif choice == "5":
        books.clear()
        print("All books cleared")

    elif choice == "6":
        print("Exiting Library System...")
        break

    else:
        print("Invalid choice. Try again.")