class publisher:
    def __init__(self, publisher_id, publisher_name):
        self.publisher_id = publisher_id
        self.publisher_name = publisher_name

    def display(self):
        print("Publisher ID:", self.publisher_id)
        print("Publisher Name:", self.publisher_name)


class book(publisher):
    def __init__(self, publisher_id, publisher_name, title, author):
        super().__init__(publisher_id, publisher_name)
        self.title = title
        self.author = author

    def display(self):
        super().display()
        print("TITLE:", self.title)
        print("AUTHOR:", self.author)


class python(book):
    def __init__(self, publisher_id, publisher_name, title, author, price, no_of_pages):
        super().__init__(publisher_id, publisher_name, title, author)
        self.price = price
        self.no_of_pages = no_of_pages

    def display(self):
        super().display()
        print("MRP:", self.price)
        print("TOTAL PAGES:", self.no_of_pages)


python_book = python(
    publisher_id="7850",
    publisher_name="RIT",
    title="Exam Pressures and Lab cycles",
    author="Nandakumar",
    price="2000",
    no_of_pages="575"
)

python_book.display()