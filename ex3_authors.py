from sqlalchemy import create_engine, String, ForeignKey, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, Session


class Base(DeclarativeBase):
    pass


class Author(Base):
    __tablename__ = "authors"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True)

    books: Mapped[list["Book"]] = relationship(back_populates="author")


class Book(Base):
    __tablename__ = "library_books"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    year: Mapped[int]
    author_id: Mapped[int] = mapped_column(ForeignKey("authors.id"))

    author: Mapped["Author"] = relationship(back_populates="books")


def print_report(session):
    authors = session.scalars(select(Author).order_by(Author.name)).all()
    for a in authors:
        titles = sorted(b.title for b in a.books)
        print(f"{a.name} ({len(titles)}): {titles}")
    print("წიგნის გარეშე:", [a.name for a in authors if not a.books])


def books_of(session, author_name):
    stmt = (
        select(Book)
        .join(Book.author)
        .where(Author.name == author_name)
        .order_by(Book.year)
    )
    return [f"{b.title} ({b.year})" for b in session.scalars(stmt)]


engine = create_engine("sqlite:///:memory:")
Base.metadata.create_all(engine)

with Session(engine) as session:
    amirejibi = Author(name="ჭაბუა ამირეჯიბი")
    gamsakhurdia = Author(name="კონსტანტინე გამსახურდია")
    javakhishvili = Author(name="მიხეილ ჯავახიშვილი")

    Book(title="დათა თუთაშხია", year=1975, author=amirejibi)
    Book(title="გორა მბორგალი", year=1994, author=amirejibi)
    Book(title="მთვარის მოტაცება", year=1935, author=gamsakhurdia)
    jakos = Book(title="ჯაყოს ხიზნები", year=1925, author=gamsakhurdia)

    session.add_all([amirejibi, gamsakhurdia, javakhishvili])
    session.commit()

    print_report(session)
    print("ამირეჯიბი:", books_of(session, "ჭაბუა ამირეჯიბი"))

    print("--- გასწორების შემდეგ ---")
    jakos.author = javakhishvili
    session.commit()

    print_report(session)
