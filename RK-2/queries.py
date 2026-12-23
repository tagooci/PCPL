from dataclasses import dataclass
from operator import itemgetter


@dataclass(frozen=True)
class Book:
    id: int
    title: str
    pages: int
    library_id: int


@dataclass(frozen=True)
class Library:
    id: int
    name: str


@dataclass(frozen=True)
class BookLibrary:
    book_id: int
    library_id: int


def query_g1(books, libraries):
    return {
        library.name: [
            book.title for book in books if book.library_id == library.id
        ]
        for library in libraries
        if library.name.startswith('А')
    }


def query_g2(books, libraries):
    result = []
    for library in libraries:
        pages = [book.pages for book in books if book.library_id == library.id]
        if pages:
            result.append((library.name, max(pages)))
    return sorted(result, key=itemgetter(1))


def query_g3(books, libraries, links):
    titles = {book.id: book.title for book in books}
    result = []
    for library in sorted(libraries, key=lambda library: library.name):
        for link in links:
            if link.library_id == library.id and link.book_id in titles:
                result.append((titles[link.book_id], library.name))
    return result
