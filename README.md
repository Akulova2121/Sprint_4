# Sprint_4

## _Список тестов, реализованных для покрытия класса BooksCollector:_
- `test_add_new_book_len_name_41_not_added`  - Метод `add_new_book`: **Тест проверяет, что книга с названием длиной 41 символ не добавляется в словарь books_genre**.
- `test_set_book_genre_valid_genre_assigned` - Метод `set_book_genre`: **Тест проверяет, что книге присваивается жанр из списка genre**.
- `test_get_book_genre_by_book_name_correct_genre` - Метод `get_book_genre`: **Тест проверяет, что корректно получен жанр книги по её имени**.
- `test_get_books_by_genre_book_without_genre_not_found` - Метод `get_books_by_genre`: **Тест проверяет, что книга не отфильтровывается без жанра**.
- `test_get_books_genre_returns_expected_dict` - Метод `get_books_genre`: **Тест проеряет, что получен словарь согласно шаблону _Название книги: Жанр книги_**.
- `test_get_books_for_children_adult_book_excluded` - Метод `get_books_for_children`: **Тест проверяет, что врослые книги не попадают в список доступных для детей**.
- `test_add_book_in_favorites_book_added` - Метод `add_book_in_favorites`: **Тест проверяет, что книга корректно добавляется в Избранное**.
- `test_delete_book_from_favorites_book_deleted` - Метод `delete_book_from_favorites`: **Тест проверяет, что книга корректно удаляется из Избранного**.
- `test_get_list_of_favorites_books_expected_list` - Метод `get_list_of_favorites_books`: **Тест проверяет, что получен корректный список Избранных книг**.

_**Дополнительно:**_ В примере теста было исправлен метод get_books_rating на get_books_genre, т.к метод get_books_rating в классе BooksCollector отсутвует и при запуске тестов отображалась ошибка, что данный атрибут в классе отсутвует.