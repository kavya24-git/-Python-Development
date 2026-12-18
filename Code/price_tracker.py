import sqlite3
import datetime
import requests
from bs4 import BeautifulSoup

# Database setup
DB_NAME = "price_tracker.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS price_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_name TEXT,
            price REAL,
            timestamp TEXT
        )
    ''')
    conn.commit()
    conn.close()

# Practice Web Scraping Function (using a legal scraping test site)
def fetch_book_price():
    url = "[link removed]"
    headers = {"User-Agent": "Mozilla/5.0"}
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, "html.parser")
            
            # Extract product title & price
            title = soup.find("h1").get_text()
            price_str = soup.find("p", class_="price_color").get_text()
            
            # Clean price string (e.g., '£51.77' -> 51.77)
            price = float(price_str.replace("£", "").replace("$", "").strip())
            
            return title, price
        else:
            print(f"Failed to fetch page. Status code: {response.status_code}")
            return None, None
    except Exception as e:
        print(f"Error fetching data: {e}")
        return None, None

def save_price(title, price):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    cursor.execute('''
        INSERT INTO price_history (product_name, price, timestamp)
        VALUES (?, ?, ?)
    ''', (title, price, timestamp))
    
    conn.commit()
    conn.close()
    print(f"Saved: {title} | Price: £{price} | Time: {timestamp}")

def check_price_drop(current_price, target_price=55.0):
    if current_price < target_price:
        print(f"\nALERT: Price dropped! Current price £{current_price} is lower than target £{target_price}")
    else:
        print(f"\nNo price drop. Current price: £{current_price}, Target: £{target_price}")

if __name__ == "__main__":
    init_db()
    title, price = fetch_book_price()
    
    if title and price:
        save_price(title, price)
        check_price_drop(price, target_price=55.0)