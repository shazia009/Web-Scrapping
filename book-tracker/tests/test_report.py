import pytest

from report import (
    Book,
    average_price,
    category_summary,
    cheapest_book,
    count_five_star_books,
    main,
)


BOOKS: list[Book] = [
    {
        "title": "The Paper Orchard",
        "category": "Mystery",
        "price": 10.0,
        "rating": 5,
        "in_stock": True,
    },
    {
        "title": "Cloud Atlas for Beginners",
        "category": "Science",
        "price": 20.0,
        "rating": 3,
        "in_stock": False,
    },
    {
        "title": "The Quiet Compass",
        "category": "Mystery",
        "price": 5.0,
        "rating": 4,
        "in_stock": True,
    },
]


def test_average_price() -> None:
    assert average_price(BOOKS) == pytest.approx(35 / 3)


def test_cheapest_book() -> None:
    assert cheapest_book(BOOKS) == BOOKS[2]


def test_count_five_star_books() -> None:
    assert count_five_star_books(BOOKS) == 1


def test_count_five_star_books_when_none_are_five_star() -> None:
    books_without_five_stars = [BOOKS[1], BOOKS[2]]
    assert count_five_star_books(books_without_five_stars) == 0


def test_category_summary() -> None:
    assert category_summary(BOOKS) == {
        "Mystery": (2, 7.5),
        "Science": (1, 20.0),
    }


def test_missing_data_file_prints_collection_instructions(
    tmp_path, capsys
) -> None:
    main(tmp_path / "missing.json")

    output = capsys.readouterr().out
    assert "missing.json was not found" in output
    assert "Collect the category data" in output
