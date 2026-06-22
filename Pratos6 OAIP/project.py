from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, func
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

engine = create_engine("sqlite:///library.db")
print(engine)

Base = declarative_base()


class Author(Base):
    __tablename__ = "authors"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    birth_year = Column(Integer)

    books = relationship("Book", back_populates="author")

    def __repr__(self):
        return f"<Author(id={self.id}, name='{self.name}', birth_year={self.birth_year})>"


class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    year = Column(Integer)
    author_id = Column(Integer, ForeignKey("authors.id"))

    author = relationship("Author", back_populates="books")

    def __repr__(self):
        return f"<Book(id={self.id}, title='{self.title}', year={self.year})>"


Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

authors = [
    Author(name="Лев Толстой", birth_year=1828),
    Author(name="Фёдор Достоевский", birth_year=1821),
    Author(name="Антон Чехов", birth_year=1860),
]
session.add_all(authors)
session.commit()

books = [
    Book(title="Война и мир", year=1869, author_id=1),
    Book(title="Преступление и наказание", year=1866, author_id=2),
    Book(title="Вишнёвый сад", year=1904, author_id=3),
    Book(title="Анна Каренина", year=1877, author_id=1),
    Book(title="Идиот", year=1869, author_id=2),
]
session.add_all(books)
session.commit()

print("\n--- Все авторы ---")
all_authors = session.query(Author).all()
for author in all_authors:
    print(author.name)

print("\nИзменение имени автора")
author_to_change = session.query(Author).filter_by(name="Антон Чехов").first()
if author_to_change:
    old_name = author_to_change.name
    author_to_change.name = "А. П. Чехов"
    session.commit()
    print(f"Имя изменено: {old_name} -> {author_to_change.name}")

print("\nУдаление книги")
book_to_delete = session.query(Book).filter_by(title="Вишнёвый сад").first()
if book_to_delete:
    deleted_title = book_to_delete.title
    session.delete(book_to_delete)
    session.commit()
    print(f"Книга удалена: {deleted_title}")

print("\nВсе книги (от новых к старым)")
books_sorted = session.query(Book).order_by(Book.year.desc()).all()
for book in books_sorted:
    print(f"{book.title} ({book.year})")

print("\nКниги, изданные после 1950")
books_after_1950 = session.query(Book).filter(Book.year > 1950).all()
for book in books_after_1950:
    print(f"{book.title} ({book.year})")

print("\nАвтор по имени")
author_found = session.query(Author).filter_by(name="Лев Толстой").first()
if author_found:
    print(author_found)

print("\nКоличество книг")
book_count = session.query(func.count(Book.id)).scalar()
print(f"Всего книг: {book_count}")

print("\nПервые 3 книги (алфавитный порядок)")
books_alpha = session.query(Book).order_by(Book.title).limit(3).all()
for book in books_alpha:
    print(book.title)

session.close()
