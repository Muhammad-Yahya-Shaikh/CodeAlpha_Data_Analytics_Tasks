import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "http://quotes.toscrape.com/"
response = requests.get(url)

if response.status_code == 200:
    print("Connection successful! Scraping data...")
    soup = BeautifulSoup(response.text, 'html.parser')
    scraped_data = []
    quote_boxes = soup.find_all('div', class_='quote')
    
    for box in quote_boxes:
        text = box.find('span', class_='text').text
        author = box.find('small', class_='author').text
        tags = [tag.text for tag in box.find_all('a', class_='tag')]
        tags_str = ", ".join(tags)
        
        scraped_data.append({
            "Quote": text,
            "Author": author,
            "Tags": tags_str
        })
    
    df = pd.DataFrame(scraped_data)
    df.to_csv('scraped_quotes.csv', index=False, encoding='utf-8-sig')
    print("Data successfully scraped and saved to 'scraped_quotes.csv'.")
else:
    print(f"Failed to connect. Error code: {response.status_code}")