class Library:
    def __init__(self):
        self.books = []  # List to store books
    
    def add_book(self, book_name, isbn=""):
        if isbn:
            # Check if ISBN already exists
            for book in self.books:
                if isinstance(book, tuple) and book[1] == isbn:
                    print(f"❌ Book with ISBN {isbn} already exists!")
                    return
            self.books.append((book_name, isbn))
            print(f"📚 Book '{book_name}' (ISBN: {isbn}) added to library!")
        else:
            self.books.append(book_name)
            print(f"📚 Book '{book_name}' added to library!")
    
    def check_isbn(self, isbn):
        """Check if ISBN exists and return book info"""
        print(f"\n🔍 Checking ISBN: {isbn}")
        found = False
        
        for book in self.books:
            if isinstance(book, tuple) and book[1] == isbn:
                print(f"✅ Book Found: '{book[0]}' (ISBN: {book[1]})")
                found = True
                break
        
        if not found:
            print(f"❌ No book found with ISBN: {isbn}")
    
    def view_books(self):
        if not self.books:
            print("No books available.")
        else:
            print("\n📚 Available Books:")
            for i, book in enumerate(self.books, 1):
                if isinstance(book, tuple):
                    print(f"{i}. {book[0]} (ISBN: {book[1]})")
                else:
                    print(f"{i}. {book}")

# Demo with ISBN input
def demo_isbn():
    library = Library()
    
    # Add books with ISBN
    print("=== ADDING BOOKS WITH ISBN ===")
    library.add_book("Python Basics", "978-0134853457")
    library.add_book("Data Structures", "978-0262033848")
    library.add_book("Machine Learning", "978-1119642256")
    
    # View all books
    print("\n=== VIEW ALL BOOKS ===")
    library.view_books()
    
    # Check ISBN
    print("\n=== CHECKING ISBNs ===")
    library.check_isbn("978-0134853457")  # Existing ISBN
    library.check_isbn("978-0000000000")  # Non-existing ISBN
    
    # Interactive ISBN check
    print("\n=== INTERACTIVE ISBN CHECK ===")
    while True:
        isbn_input = input("\nEnter ISBN to check (or 'quit' to exit): ").strip()
        if isbn_input.lower() == 'quit':
            break
        library.check_isbn(isbn_input)

# Run the demo
demo_isbn()