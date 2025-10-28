class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_available = True
    
    def __str__(self):
        status = "✅ Available" if self.is_available else "❌ Borrowed"
        return f"'{self.title}' by {self.author} (ISBN: {self.isbn}) - {status}"  # Added ISBN here

class Library:
    def __init__(self, name):
        self.name = name
        self.books = []
    
    def add_book(self, title, author, isbn):
        # Check if book already exists
        for book in self.books:
            if book.isbn == isbn:
                print(f"❌ Book with ISBN {isbn} already exists!")
                return
        
        new_book = Book(title, author, isbn)
        self.books.append(new_book)
        print(f"📚 Book '{title}' by {author} (ISBN: {isbn}) added successfully!")
    
    def view_all_books(self):
        if not self.books:
            print("❌ No books in the library.")
            return
        
        print(f"\n{'='*80}")
        print(f"📚 ALL BOOKS IN {self.name.upper()}")
        print(f"{'='*80}")
        available_count = 0
        for i, book in enumerate(self.books, 1):
            print(f"{i}. {book}")  # This will now show ISBN
            if book.is_available:
                available_count += 1
        print(f"{'='*80}")
        print(f"Total books: {len(self.books)} | Available: {available_count} | Borrowed: {len(self.books) - available_count}")
    
    # Add a new method to display ISBNs specifically
    def show_all_isbns(self):
        """Display all ISBN numbers in the library"""
        if not self.books:
            print("❌ No books in the library.")
            return
        
        print(f"\n{'='*50}")
        print(f"📋 ALL ISBN NUMBERS IN {self.name.upper()}")
        print(f"{'='*50}")
        for i, book in enumerate(self.books, 1):
            print(f"{i}. {book.isbn} - '{book.title}' by {book.author}")
        print(f"{'='*50}")

def main():
    # Create a library
    library = Library("City Central Library")
    
    # Add some sample books
    sample_books = [
        ("Python Basics", "John Smith", "978-0134853457"),
        ("Data Structures", "Jane Doe", "978-0262033848"),
        ("Machine Learning", "Alice Johnson", "978-1119642256"),
        ("Web Development", "Bob Wilson", "978-1492052209"),
        ("Database Systems", "Carol Brown", "978-0133970777")
    ]
    
    for title, author, isbn in sample_books:
        library.add_book(title, author, isbn)
    
    while True:
        print(f"\n{'🏛️ LIBRARY MANAGEMENT SYSTEM '.center(50, '=')}")
        print("1. 📚 View All Books (with ISBN)")
        print("2. 📖 View Available Books")
        print("3. 📋 View All ISBN Numbers")
        print("4. ➕ Add New Book")
        print("5. 📥 Borrow a Book")
        print("6. 📤 Return a Book")
        print("7. 🔍 Search Books")
        print("8. 🚪 Exit")
        print("="*50)
        
        choice = input("Enter your choice (1-8): ").strip()
        
        if choice == '1':
            library.view_all_books()
        
        elif choice == '2':
            library.view_available_books()
        
        elif choice == '3':
            library.show_all_isbns()
        
        elif choice == '4':
            print("\n➕ ADD NEW BOOK")
            title = input("Enter book title: ").strip()
            author = input("Enter author name: ").strip()
            isbn = input("Enter ISBN: ").strip()
            
            if title and author and isbn:
                library.add_book(title, author, isbn)
            else:
                print("❌ Please fill all fields!")
        
        elif choice == '5':
            print("\n📥 BORROW A BOOK")
            library.show_all_isbns()  # Show ISBNs first
            isbn = input("Enter ISBN of the book to borrow: ").strip()
            if isbn:
                library.borrow_book(isbn)
            else:
                print("❌ Please enter ISBN!")
        
        elif choice == '6':
            print("\n📤 RETURN A BOOK")
            library.show_all_isbns()  # Show ISBNs first
            isbn = input("Enter ISBN of the book to return: ").strip()
            if isbn:
                library.return_book(isbn)
            else:
                print("❌ Please enter ISBN!")
        
        elif choice == '7':
            print("\n🔍 SEARCH BOOKS")
            keyword = input("Enter title, author, or ISBN to search: ").strip()
            if keyword:
                library.search_books(keyword)
            else:
                print("❌ Please enter search keyword!")
        
        elif choice == '8':
            print("👋 Thank you for using the Library Management System!")
            break
        
        else:
            print("❌ Invalid choice! Please enter a number between 1-8.")
        
        input("\nPress Enter to continue...")

# Run the demo
if __name__ == "__main__":
    main()