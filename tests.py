import pytest
from main import BooksCollector


class TestBooksCollector:

    def test_add_new_book_add_two_books(self, collector):
        collector.add_new_book('Ритуал')
        collector.add_new_book('Талантливый мистер Рипли')
        assert len(collector.get_books_genre()) == 2

    @pytest.mark.parametrize("name", [
        "Обычное имя",
        "Фантастические звери и места их обитания",
        "А"
    ])
    def test_add_new_book_valid_names(self, collector, name):
        collector.add_new_book(name)
        assert name in collector.books_genre

    def test_set_book_genre_check_genre(self, collector):
        collector.add_new_book('Десять негритят')
        collector.set_book_genre('Десять негритят', 'Детективы')
        assert collector.get_book_genre('Десять негритят') == 'Детективы'

    def test_get_book_genre_returns_correct_genre(self, collector):
        collector.add_new_book('Благие знамения')
        collector.set_book_genre('Благие знамения', 'Комедии')
        assert collector.get_book_genre('Благие знамения') == 'Комедии'

    def test_get_books_with_specific_genre_returns_correct_list_of_books(self, collector):
        collector.add_new_book('Солярис')
        collector.set_book_genre('Солярис', 'Фантастика')
        collector.add_new_book('Дневник Бриджит Джонс')
        collector.set_book_genre('Дневник Бриджит Джонс', 'Комедии')
        list_of_books = collector.get_books_with_specific_genre('Фантастика')
        assert list_of_books == ['Солярис']

    def test_get_books_genre_returns_correct_dictionary(self, collector):
        collector.add_new_book('Дюна')
        collector.set_book_genre('Дюна', 'Фантастика')
        collector.add_new_book('Сияние')
        collector.set_book_genre('Сияние', 'Ужасы')
        dictionary = {
            'Дюна': 'Фантастика',
            'Сияние': 'Ужасы'
        }
        assert collector.get_books_genre() == dictionary

    def test_get_books_for_children_returns_only_child_books(self, collector):      
        collector.add_new_book('Незнайка на Луне')
        collector.set_book_genre('Незнайка на Луне', 'Мультфильмы')
        collector.add_new_book('Оно')
        collector.set_book_genre('Оно', 'Ужасы')
        children_books = collector.get_books_for_children()
        assert children_books == ['Незнайка на Луне']

    def test_add_book_in_favorites_adds_book_check(self, collector):
        collector.add_new_book('Маугли')
        collector.add_book_in_favorites('Маугли')
        assert collector.get_list_of_favorites_books() == ['Маугли']

    def test_delete_book_from_favorites_removes_book_check(self, collector):
        collector.add_new_book('Ходячий замок')
        collector.add_book_in_favorites('Ходячий замок')
        assert collector.get_list_of_favorites_books() == ['Ходячий замок']
        collector.delete_book_from_favorites('Ходячий замок')
        assert collector.get_list_of_favorites_books() == []
    
    def test_get_list_of_favorites_books_returns_all_favorites(self, collector):
        collector.add_new_book('Девушка с татуировкой дракона')
        collector.add_new_book('Человек-амфибия')
        collector.add_new_book('Собачье сердце')
        collector.add_book_in_favorites('Девушка с татуировкой дракона')
        collector.add_book_in_favorites('Человек-амфибия')
        collector.add_book_in_favorites('Собачье сердце')
        favorites = collector.get_list_of_favorites_books()
        assert favorites == ['Девушка с татуировкой дракона', 'Человек-амфибия', 'Собачье сердце']
