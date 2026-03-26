# Quotes Web Scraper (Python)

This project is a simple **web scraping script** built using Python. It extracts quotes, authors, and tags from multiple pages of a website and stores the data in a structured CSV file.

The project was created to practice **web scraping, data extraction, and working with APIs/libraries like BeautifulSoup and Pandas**.

---

## Features

- Scrapes quotes from multiple pages automatically
- Extracts:
  - Quote text
  - Author name
  - Tags
- Stores data in a clean CSV format
- Handles pagination using a loop
- Beginner-friendly and easy to understand

---

## Technologies Used

- Python
- requests
- BeautifulSoup (bs4)
- pandas

---

## How It Works

1. The script sends a request to the website.
2. It parses the HTML using BeautifulSoup.
3. Extracts quote details (text, author, tags).
4. Loops through all pages until no data is found.
5. Saves the collected data into a CSV file.

---

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/ShayanAli303/quotes-web-scraper.git
   ```

2. Install dependencies:
   ```bash
   pip install requests beautifulsoup4 pandas
   ```

3. Run the script:
   ```bash
   python scraper.py
   ```

---

## Output

The script generates a file:

```
quotes_data.csv
```

Example data:

| Quote | Author | Tags |
|------|--------|------|
| "Life is what happens..." | John Lennon | life, music |

---

## Learning Outcomes

- Understanding how web scraping works
- Handling pagination in scraping
- Extracting structured data from HTML
- Working with CSV files using pandas

---

## Author

Shayan Ali  
Software Engineering Student  
GitHub: https://github.com/ShayanAli303

---

## Note

This project is for **educational purposes only**. Always respect a website’s terms of service before scraping.
