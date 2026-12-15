from main import BooksCollector
import pytest

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 2
        assert len(collector.get_books_genre()) == 2

    # напиши свои тесты ниже
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()

    @pytest.fixture
    def collector(self):
        return BooksCollector()


   
    def test_add_new_book_len_name_41_not_added(self, collector):
        book_name = "A" * 41
        collector.add_new_book(book_name)
                
        assert book_name not in collector.get_books_genre()


    
    @pytest.mark.parametrize('genre', ['Фантастика', 'Ужасы', 'Детективы', 'Мультфильмы', 'Комедии'])
    def test_set_book_genre_valid_genre_assigned(self, collector, genre):
        book_name = 'Название книги'
        collector.add_new_book(book_name)
        collector.set_book_genre(book_name, genre)
        
        assert collector.get_book_genre(book_name) == genre



    def test_get_book_genre_by_book_name_correct_genre(self, collector):
        collector.add_new_book('Марсианин')
        collector.set_book_genre('Марсианин', 'Фантастика')

        assert collector.get_book_genre('Марсианин') == 'Фантастика'



    def test_get_books_by_genre_book_without_genre_not_found(self, collector):
        book_with_genre = 'Марсианин'
        book_without_genre = 'Автостопом по галактике'

        collector.get_book_genre(book_with_genre)
        collector.get_book_genre(book_without_genre)
        collector.set_book_genre(book_with_genre, 'Фантастика')

        assert book_without_genre not in collector.get_books_with_specific_genre('Фантастика')


    
    def test_get_books_genre_returns_expected_dict(self, collector):
        collector.add_new_book('Коралина')
        collector.add_new_book('Трое в лодке, не считая собаки')
        collector.set_book_genre('Коралина', 'Мультфильмы')

        actual_result  = collector.get_books_genre()
        expected_result = {'Коралина':'Мультфильмы', 'Трое в лодке, не считая собаки':''}

        assert actual_result == expected_result



    @pytest.mark.parametrize('genre',('Ужасы','Детективы'))
    def test_get_books_for_children_adult_book_excluded(self, collector, genre):
        adult_book = 'Взрослая книга'
        collector.add_new_book(adult_book)
        collector.set_book_genre(adult_book, genre)

        assert adult_book not in collector.get_books_for_children()



    def test_add_book_in_favorites_book_added(self, collector):
        book_name = 'Марсианин'
        collector.add_new_book(book_name)
        collector.add_book_in_favorites(book_name)

        assert book_name in collector.favorites



    def test_delete_book_from_favorites_book_deleted(self, collector):
        collector.add_new_book('Книга 1')
        collector.add_new_book('Книга 2')
        collector.add_new_book('Книга 3')
        collector.add_book_in_favorites('Книга 1')
        collector.add_book_in_favorites('Книга 2')
        collector.add_book_in_favorites('Книга 3')
        collector.delete_book_from_favorites('Книга 2')

        assert "Книга 2" not in collector.favorites
        assert "Книга 1" in collector.favorites
        assert "Книга 3" in collector.favorites


   
    def test_get_list_of_favorites_books_expected_list(self, collector):
        collector.add_new_book('Книга 1')
        collector.add_new_book('Книга 2')
        collector.add_book_in_favorites('Книга 1')
        collector.add_book_in_favorites('Книга 2')

        actual_result = collector.get_list_of_favorites_books()
        expected_result = ['Книга 1', 'Книга 2']

        assert actual_result == expected_result