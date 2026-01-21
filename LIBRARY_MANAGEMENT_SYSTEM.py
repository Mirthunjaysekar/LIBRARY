books = []

while True:
    print("\nLibrary Menu")
    print("1. Add Book")
    print("2. View Books")
    print("3. Remove Book")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        book = input("Enter book name: ")
        books.append(book)
        print("Book added")

    elif choice == "2":
        if not books:
            print("No books available")
        else:
            for i in range(len(books)):
                print(i + 1, books[i])

    elif choice == "3":
        book = input("Enter book name to remove: ")
        if book in books:
            books.remove(book)
            print("Book removed")
        else:
            print("Book not found")

    elif choice == "4":
        print("Exiting...")
        break

    else:
        print("Invalid choice")
