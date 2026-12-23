from queries import Book, BookLibrary, Library, query_g1, query_g2, query_g3


def main():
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
    links = [BookLibrary(book.id, book.library_id) for book in books]
    links.extend([BookLibrary(1, 2), BookLibrary(2, 3)])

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
