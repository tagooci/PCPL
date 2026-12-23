import unittest

from queries import Book, BookLibrary, Library, query_g1, query_g2, query_g3


class QueryTests(unittest.TestCase):
    def setUp(self):
        self.libraries = [
            Library(1, 'Городская'),
            Library(2, 'Академическая'),
            Library(3, 'Архивная'),
        ]
        self.books = [
            Book(1, 'История', 500, 1),
            Book(2, 'Физика', 200, 2),
            Book(3, 'Алгебра', 300, 2),
        ]

    def test_g1_selects_libraries_starting_with_a(self):
        result = query_g1(self.books, self.libraries)
        self.assertEqual(result, {
            'Академическая': ['Физика', 'Алгебра'],
            'Архивная': [],
        })

    def test_g2_sorts_libraries_by_max_pages(self):
        result = query_g2(self.books, self.libraries)
        self.assertEqual(result, [
            ('Академическая', 300),
            ('Городская', 500),
        ])

    def test_g3_lists_shared_books_by_library(self):
        links = [BookLibrary(1, 1), BookLibrary(2, 2), BookLibrary(1, 2)]
        result = query_g3(self.books, self.libraries, links)
        self.assertEqual(result, [
            ('Физика', 'Академическая'),
            ('История', 'Академическая'),
            ('История', 'Городская'),
        ])


if __name__ == '__main__':
    unittest.main()
