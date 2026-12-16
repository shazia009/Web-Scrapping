import json
import math
from pathlib import Path
from typing import TypedDict


class Book(TypedDict):
    title: str
    category: str
    price: float
    rating: int
    in_stock: bool


DATA_FILE = Path(__file__).with_name("books.json")


def average_price(books: list[Book]) -> float:
    if not books:
        return 0.0
    return math.fsum(book["price"] for book in books) / len(books)


def cheapest_book(books: list[Book]) -> Book | None:
    return min(books, key=lambda book: book["price"], default=None)


def count_five_star_books(books: list[Book]) -> int:
    return sum(book["rating"] == 5 for book in books)


def category_summary(books: list[Book]) -> dict[str, tuple[int, float]]:
    books_by_category: dict[str, list[Book]] = {}
    for book in books:
        books_by_category.setdefault(book["category"], []).append(book)

    return {
        category: (len(category_books), average_price(category_books))
        for category, category_books in books_by_category.items()
    }


def load_books(path: Path) -> list[Book]:
    return json.loads(path.read_text(encoding="utf-8"))


def main(data_path: Path | None = None) -> None:
    path = data_path or DATA_FILE
    try:
        books = load_books(path)
    except FileNotFoundError:
        print(
            f"{path.name} was not found. Collect the category data and save it "
            "to books.json, then run `uv run python report.py`."
        )
        return

    print(f"Books tracked: {len(books)}")
    print(f"Average price: £{average_price(books):.2f}")

    cheapest = cheapest_book(books)
    if cheapest is None:
        print("Cheapest book: n/a")
    else:
        print(
            f"Cheapest book: {cheapest['title']} "
            f"({cheapest['category']}) - £{cheapest['price']:.2f}"
        )

    print(f"5-star books: {count_five_star_books(books)}")
    print("By category:")
    for category, (count, avg_price) in category_summary(books).items():
        print(f"  {category}: {count} books, average price £{avg_price:.2f}")


if __name__ == "__main__":
    main()
