# Book tracker

This project stores book details from the Travel, Mystery, and Science
categories at [Books to Scrape](https://books.toscrape.com/) in `books.json`.
The report uses only this local file; it does not call Firecrawl or an LLM.

## Run the report and tests

```powershell
uv run python report.py
uv run pytest
```

Prices in `books.json` are numeric pound amounts. The report prints the total
book count, overall average price, cheapest book, five-star count, and each
category's count and average price.

## Collect the data again

Use the Firecrawl MCP server to map `https://books.toscrape.com/` first and
confirm the category URLs below. Do not crawl the full site. Scrape only these
pages and any pagination links within Mystery:

- Travel: `https://books.toscrape.com/catalogue/category/books/travel_2/index.html`
- Mystery: `https://books.toscrape.com/catalogue/category/books/mystery_3/index.html`
- Science: `https://books.toscrape.com/catalogue/category/books/science_22/index.html`

Collect every book's full title, category, numeric price in pounds, whole-number
rating, and stock status. Replace `books.json` with one list of objects with
exactly the keys `title`, `category`, `price`, `rating`, and `in_stock`. Check
the counts and sample records in a browser before running the report.

Firecrawl MCP was not available in the session used to create this snapshot.
The pages were read in the integrated browser instead; the recollection steps
above describe the required Firecrawl workflow.

## Data verification

Opened each category page in the browser and compared its displayed result
count with `books.json`:

| Category | Page count | JSON count |
| --- | ---: | ---: |
| Travel | 11 | 11 |
| Mystery | 32 (20 + 12 across two pages) | 32 |
| Science | 14 | 14 |

Compared title, category, price, rating, and stock status for the first three
books in each category against the browser-rendered cards:

| Category | Book | Price | Rating | In stock |
| --- | --- | ---: | ---: | --- |
| Travel | It's Only the Himalayas | £45.17 | 2 | Yes |
| Travel | Full Moon over Noah’s Ark: An Odyssey to Mount Ararat and Beyond | £49.43 | 4 | Yes |
| Travel | See America: A Celebration of Our National Parks & Treasured Sites | £48.87 | 3 | Yes |
| Mystery | Sharp Objects | £47.82 | 4 | Yes |
| Mystery | In a Dark, Dark Wood | £19.63 | 1 | Yes |
| Mystery | The Past Never Ends | £56.50 | 4 | Yes |
| Science | The Most Perfect Thing: Inside (and Outside) a Bird's Egg | £42.96 | 4 | Yes |
| Science | Immunity: How Elie Metchnikoff Changed the Course of Modern Medicine | £57.36 | 5 | Yes |
| Science | Sorting the Beef from the Bull: The Science of Food Fraud Forensics | £44.74 | 4 | Yes |

No corrections were needed. The site notes that its demo prices and ratings
were assigned randomly.