import unittest
from main import (Book, Library, BookLibrary, books, libraries,
                  book_libraries, query_g1, query_g2, query_g3)


class QueryTests(unittest.TestCase):
    def test_g1(self):
        self.assertEqual(query_g1(books, libraries), {
            'Академическая библиотека': ['Алгоритмы', 'Python на практике'],
            'Архитектурная библиотека': ['История архитектуры', 'Основы композиции'],
        })

    def test_g2(self):
        self.assertEqual(query_g2(books, libraries), [
            ('Городская библиотека', 480),
            ('Архитектурная библиотека', 600),
            ('Академическая библиотека', 900),
        ])

    def test_g3(self):
        links = book_libraries + [BookLibrary(1, 2), BookLibrary(2, 3)]
        result = query_g3(books, libraries, links)
        self.assertEqual(len(result), 7)
        self.assertEqual([name for _, name in result],
                         sorted(name for _, name in result))
        self.assertIn(('Алгоритмы', 'Городская библиотека'), result)
        self.assertIn(('Python на практике', 'Архитектурная библиотека'), result)

    def test_empty_library_and_duplicate_names(self):
        libs = [Library(1, 'А'), Library(2, 'Б'), Library(3, 'Б')]
        sample = [Book(1, 'Книга', 10, 2), Book(2, 'Другая', 30, 3)]
        self.assertEqual(query_g1(sample, libs), {'А': []})
        self.assertEqual(query_g2(sample, libs), [('Б', 10), ('Б', 30)])
        self.assertEqual(query_g3([], libs, []), [])

    def test_keys(self):
        self.assertEqual(len({b.id for b in books}), len(books))
        self.assertEqual(len({l.id for l in libraries}), len(libraries))
        self.assertTrue(all(b.library_id in {l.id for l in libraries} for b in books))
        for link in book_libraries + [BookLibrary(1, 2), BookLibrary(2, 3)]:
            self.assertIn(link.book_id, {b.id for b in books})
            self.assertIn(link.library_id, {l.id for l in libraries})


if __name__ == '__main__':
    unittest.main()
