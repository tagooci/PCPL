"""РК №1. Шебордаев А. Д., ИУ5-34Б. Вариант 13, запросы Г."""
from dataclasses import dataclass
from operator import itemgetter


@dataclass(frozen=True)
class Book:
    """Книга; pages - число страниц, library_id - основная библиотека."""
    id: int
    title: str
    pages: int
    library_id: int


@dataclass(frozen=True)
class Library:
    """Библиотека."""
    id: int
    name: str


@dataclass(frozen=True)
class BookLibrary:
    """Связь книги и библиотеки многие-ко-многим."""
    book_id: int
    library_id: int


libraries = [
    Library(1, 'Академическая библиотека'),
    Library(2, 'Городская библиотека'),
    Library(3, 'Архитектурная библиотека'),
]
books = [
    Book(1, 'Алгоритмы', 900, 1),
    Book(2, 'Python на практике', 400, 1),
    Book(3, 'Мастер и Маргарита', 480, 2),
    Book(4, 'История архитектуры', 600, 3),
    Book(5, 'Основы композиции', 320, 3),
]
book_libraries = [
    BookLibrary(1, 1), BookLibrary(2, 1), BookLibrary(3, 2),
    BookLibrary(4, 3), BookLibrary(5, 3),
]


def query_g1(books, libraries):
    """Г1: библиотеки на А и их книги (один-ко-многим)."""
    return {
        lib.name: [book.title for book in books
                   if book.library_id == lib.id]
        for lib in libraries if lib.name.startswith('А')
    }


def query_g2(books, libraries):
    """Г2: максимум страниц; сортировка по возрастанию максимума."""
    maxima = [
        (lib.name, max(book.pages for book in books
                       if book.library_id == lib.id))
        for lib in libraries
        if any(book.library_id == lib.id for book in books)
    ]
    return sorted(maxima, key=itemgetter(1))


def query_g3(books, libraries, links):
    """Г3: все связи многие-ко-многим, сортировка по библиотеке."""
    related = [
        (book.title, lib.name)
        for lib in libraries for link in links for book in books
        if link.library_id == lib.id and link.book_id == book.id
    ]
    return sorted(related, key=itemgetter(1))


def main():
    # Две дополнительные связи: книги 1 и 2 есть в двух библиотеках.
    links = book_libraries + [BookLibrary(1, 2), BookLibrary(2, 3)]
    print('Задание Г1. Библиотеки на А и их книги:')
    for name, titles in query_g1(books, libraries).items():
        print(f'{name}: {", ".join(titles)}')
    print('\nЗадание Г2. Максимальное число страниц (по возрастанию):')
    for name, pages in query_g2(books, libraries):
        print(f'{name}: {pages}')
    print('\nЗадание Г3. Книги и библиотеки (по библиотекам):')
    for title, name in query_g3(books, libraries, links):
        print(f'{name}: {title}')


if __name__ == '__main__':
    main()
