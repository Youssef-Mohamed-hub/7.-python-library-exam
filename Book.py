



class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True

    def borrow(self):
        if self.available:
            self.available = False
            print(f"You borrowed '{self.title}'.")
        else:
            print(f"'{self.title}' is not available now.")

    def return_book(self):
        self.available = True
        print(f"You returned '{self.title}'.")

    def display_info(self):
        status = "Available" if self.available else "Borrowed"
        print(f"Title: {self.title}, Author: {self.author}, Status: {status}")


library = []

# Add 3 books
for i in range(3):
    title = input(f"Enter title for book {i+1}: ")
    author = input(f"Enter author for book {i+1}: ")
    library.append(Book(title, author))

# Main menu loop
while True:
    print("\n--- Library Menu ---")
    print("1. Show all books")
    print("2. Borrow a book")
    print("3. Return a book")
    print("4. Show available count")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        for book in library:
            book.display_info()

    elif choice == "2":
        title = input("Enter book title to borrow: ")
        found = False
        for book in library:
            if book.title.lower() == title.lower():
                book.borrow()
                found = True
                break
        if not found:
            print("Book not found.")

    elif choice == "3":
        title = input("Enter book title to return: ")
        found = False
        for book in library:
            if book.title.lower() == title.lower():
                book.return_book()
                found = True
                break
        if not found:
            print("Book not found.")

    elif choice == "4":
        count = 0
        for book in library:
            if book.available:
                count += 1
        print(f"Available books: {count}")

    elif choice == "5":
        print("Exiting... Goodbye!")
        break

    else:
        print("Invalid choice, please try again.")

