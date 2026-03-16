class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = True   # Book is available by default

    def check_out(self):
        if self.available:
            self.available = False
            print(f"'{self.title}' has been checked out.")
        else:
            print(f"'{self.title}' is already checked out.")

    def return_book(self):
        if not self.available:
            self.available = True
            print(f"'{self.title}' has been returned.")
        else:
            print(f"'{self.title}' is already available.")

    def status(self):
        if self.available:
            return "Available"
        else:
            return "Not Available"
