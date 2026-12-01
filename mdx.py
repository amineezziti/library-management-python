class Person:
    """Parent Class representing a general person in the library."""
    def __init__(self, name:str, age: int, role:str):
        self.name = name
        self.age = age
        self.role = role

    def get_details(self) ->str:
        """Returns basic details of the person."""
        return f"Name: {self.name} | Age: {self.age} | Role: {self.role}"

    def greet(self) ->str:
        """A simple greeting method."""
        return f"Hello, my name is {self.name}."

    def perform_action(self) ->str:
        """A generic method meant to be overridden by child classes."""
        return f"{self.name} is looking around the library."


class Student(Person):
    """Child Class representing a Student."""
    def __init__(self, name:str, age: int, student_id:str):
        # Using super() to initialize parent attributes
        super().__init__(name, age, role="Student")
        self.student_id = student_id
        self.borrowed_books = []  # List to store borrowed Book objects

    # Overriding the get_details method
    def get_details(self) ->str:
        parent_details = super().get_details()
        books_titles = [book.title for book in self.borrowed_books]
        books_srtstr = ", ".join(books_titles) if books_titles else "None"
        return f"{parent_details} | ID: {self.student_id} | Borrowed: [{books_srtstr}]"

    # Overriding the perform_action method
    def perform_action(self) ->str:
        return f"Student {self.name} is studying in the quiet zone."

    def add_book_to_list(self, book):
        """Adds a book object to the student's borrowed list."""
        self.borrowed_books.append(book)

    def remove_book_from_list(self, book):
        """Removes a book object from the student's borrowed list."""
        if book in self.borrowed_books:
            self.borrowed_books.remove(book)


class Librarian(Person):
    """Child Class representing a Librarian."""
    def __init__(self, name:str, age: int, employee_id:str):
        # Using super() to initialize parent attributes
        super().__init__(name, age, role="Librarian")
        self.employee_id = employee_id
        self.managed_sections = ["Main Hall", "Reference Desk"]

    # Overriding the get_details method
    def get_details(self) ->str:
        parent_details = super().get_details()
        sections = ", ".join(self.managed_sections)
        return f"{parent_details} | Employee ID: {self.employee_id} | Managed Sections: [{sections}]"

    # Overriding the perform_action method
    def perform_action(self) ->str:
        return f"Librarian {self.name} is currently organizing the bookshelves."

    def issue_badge(self) ->str:
        """Simulates issuing a temporary access badge."""
        return f"Librarian {self.name} generated a temporary shift pass for ID {self.employee_id}."


class Book:
    """Independent Class representing a Book."""
    def __init__(self, title:str, author:str, isbn:str):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_available = True  # Tracks status

    def get_book_info(self) ->str:
        """Returns formatted book information."""
        status = "Available" if self.is_available else "Borrowed"
        return f"'{self.title}' by {self.author} (ISBN: {self.isbn}) [{status}]"

    def change_status(self, availability: bool):
        """Updates the availability of the book."""
        self.is_available = availability

    def check_isbn(self) ->str:
        """Returns the specific tracking identifier."""
        return f"Book tracking code: {self.isbn}"


# ==========================================
# SYSTEM SETUP & SEED DATA (6 Initial Objects)
# ==========================================

# Lists to store multiple objects
books_list = [
    Book("The Great Gatsby", "F. Scott Fitzgerald", "B001"),
    Book("To Kill a Mockingbird", "Harper Lee", "B002"),
    Book("1984", "George Orwell", "B003")
]

students_list = [
    Student("Alice Smith", 20, "S101"),
    Student("Bob Jones", 22, "S102")
]

# Librarian object to complete the 6 required objects
librarian_staff = [
    Librarian("Mr. Clark", 45, "E501")
]

# Total initial objects across lists: 3 Books + 2 Students + 1 Librarian = 6 Objects.


# ==========================================
# INTERACTIVE TERMINAL MENU
# ==========================================
def main():
    while True:
        print("\n====================================")
        print("    LIBRARY MANAGEMENT SYSTEM       ")
        print("====================================")
        print("1. Add a New Student")
        print("2. Add a New Book")
        print("3. Borrow a Book")
        print("4. Return a Book")
        print("5. Display All Books")
        print("6. Display All Students")
        print("7. Exit the Program")
        print("====================================")
        
        choice = input("Enter your choice (1-7): ").srtstrip()
        
        if choice == "1":
            print("\n--- Add New Student ---")
            name = input("Enter student name: ")
            try:
                age = int(input("Enter student age: "))
            except ValueError:
                print("Invalid age. Defaulting to 18.")
                age = 18
            student_id = input("Enter student ID: ")
            
            new_student = Student(name, age, student_id)
            students_list.append(new_student)
            print(f"Success: Added {new_student.name} to the system.")

        elif choice == "2":
            print("\n--- Add New Book ---")
            title = input("Enter book title: ")
            author = input("Enter book author: ")
            isbn = input("Enter book ISBN: ")
            
            new_book = Book(title, author, isbn)
            books_list.append(new_book)
            print(f"Success: Added '{new_book.title}' to the catalog.")

        elif choice == "3":
            print("\n--- Borrow a Book ---")
            if not students_list or not books_list:
                print("Error: Make sure you have both registered students and books.")
                continue
                
            # Find Student
            s_id = input("Enter Student ID: ")
            student = next((s for s in students_list if s.student_id == s_id), None)
            
            if not student:
                print("Student not found.")
                continue
                
            # Find Book
            b_title = input("Enter Book Title to borrow: ")
            book = next((b for b in books_list if b.title.lower() == b_title.lower()), None)
            
            if not book:
                print("Book not found in library.")
            elif not book.is_available:
                print("Sorry, this book is already borrowed by someone else.")
            else:
                book.change_status(False)
                student.add_book_to_list(book)
                print(f"Success: {student.name} successfully borrowed '{book.title}'.")

        elif choice == "4":
            print("\n--- Return a Book ---")
            s_id = input("Enter Student ID: ")
            student = next((s for s in students_list if s.student_id == s_id), None)
            
            if not student:
                print("Student not found.")
                continue
                
            if not student.borrowed_books:
                print("This student has no books currently borrowed.")
                continue
                
            b_title = input("Enter Book Title to return: ")
            book = next((b for b in student.borrowed_books if b.title.lower() == b_title.lower()), None)
            
            if not book:
                print("This student does not have that book checked out.")
            else:
                book.change_status(True)
                student.remove_book_from_list(book)
                print(f"Success: '{book.title}' has been safely returned.")

        elif choice == "5":
            print("\n--- Library Catalog ---")
            if not books_list:
                print("No books available in the system.")
            else:
                for idx, book in enumerate(books_list, 1):
                    # Requirement Check: Display info using class methods instead of printing variables directly
                    print(f"{idx}. {book.get_book_info()}")

        elif choice == "6":
            print("\n--- Registered Students ---")
            if not students_list:
                print("No students registered yet.")
            else:
                for idx, student in enumerate(students_list, 1):
                    # Requirement Check: Display info using class methods instead of printing variables directly
                    print(f"{idx}. {student.get_details()}")

        elif choice == "7":
            print("\nThank you for using the Library Management System. Goodbye!")
            break
            
        else:
            print("Invalid input! Please select a valid number from 1 to 7.")

if __name__ == "__main__":
    main()