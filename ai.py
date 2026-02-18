class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = True

    def borrow(self):
        if self.available:
            self.available = False
        else:
            print("الكتاب غير متاح حالياً")

    def return_book(self):
        self.available = True


class User:
    def __init__(self, name, user_id):
        self.name = name
        self.user_id = user_id
        self.borrowed_books = []

    def borrow_book(self, book):
        if book.available:
            book.borrow()
            self.borrowed_books.append(book)
            print(f"{self.name} استعار كتاب: {book.title}")
        else:
            print("الكتاب غير متاح للاستعارة")

    def return_book(self, book):
        if book in self.borrowed_books:
            book.return_book()
            self.borrowed_books.remove(book)
            print(f"{self.name} أعاد كتاب: {book.title}")
        else:
            print("هذا الكتاب غير مسجل عند المستخدم")


class Library:
    def __init__(self):
        self.books = []
        self.users = []

    def add_book(self, book):
        self.books.append(book)
        print(f"تمت إضافة الكتاب: {book.title}")

    def add_user(self, user):
        self.users.append(user)
        print(f"تمت إضافة المستخدم: {user.name}")

    def lend_book(self, book_title, user_id):
        book = next((b for b in self.books if b.title == book_title), None)
        user = next((u for u in self.users if u.user_id == user_id), None)

        if book and user:
            user.borrow_book(book)
        else:
            print("الكتاب أو المستخدم غير موجود")

    def receive_book(self, book_title, user_id):
        book = next((b for b in self.books if b.title == book_title), None)
        user = next((u for u in self.users if u.user_id == user_id), None)

        if book and user:
            user.return_book(book)
        else:
            print("الكتاب أو المستخدم غير موجود")


# مثال تشغيل
library = Library()

book1 = Book("Python Basics", "John Doe", "123")
book2 = Book("OOP Concepts", "Jane Smith", "456")

user1 = User("Ahmed", "U1")

library.add_book(book1)
library.add_book(book2)
library.add_user(user1)

library.lend_book("Python Basics", "U1")
library.receive_book("Python Basics", "U1")