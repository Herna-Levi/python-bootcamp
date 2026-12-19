class Book:
    def __init__(self,title,name,author):
        self.title = title
        self.genre = name
        self.author = author


    def __str__(self):
        return f"Title: {self.title}, Genre: {self.genre}, Author: {self.author}"



book1 = Book("The Hobbit","Fantasy","Tolkien")
book2 = Book("LOTR","Fantasy","Tolkien")
book3 = Book("Narnia","Fantasy","CS Lewis")
print(book1,book2,book3)
