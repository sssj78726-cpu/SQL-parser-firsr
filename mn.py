import requests
from bs4 import BeautifulSoup
import sqlite3
conn = sqlite3.connect('books.db')
cursor = conn.cursor()

cursor.execute('''CREATE TABLE IF NOT EXISTS books
id INTEGER PRIMARY KEY,title TEXT,price INTEGER,url TEXT''')

url = 'https://books.toscrape.com/'
response = requests.get(url)
soup = BeautifulSoup(response.text,'html.parser')

titles = soup.find_all('h3')
prices = soup.find_all('p',class_ = 'price_color')

for title, price in zip(titles,prices):
    link = title.find('a').get('href')
    book_url = 'https://books.toscrape.com/' + link
    cursor.execute("INSERT INTO books (title,price,url) VALUES (?,?,?)",(title.text,price.text,book_url))
    conn.commit()
    print(f'{title.text} -> {price.text} -> {book_url}')
conn.close()
