import requests 
from bs4 import BeautifulSoup 

# 1. Menentukan URL target
url = 'https://quotes.toscrape.com/'

# 2. Mengirim permintaan ke situs
response = requests.get(url)
print("Status:", response.status_code) # 200 artinya berhasil

# 3. Parsing HTML
soup = BeautifulSoup(response.text, 'html.parser')

# 4. Menemukan elemen kutipan dan penulis
quotes = soup.find_all('span', class_='text')
authors = soup.find_all('small', class_='author')

# 5. Menampilkan hasil
print("\nHasil Web Scraping:\n")
for i in range(len(quotes)):
    print(f"{i+1}. {quotes[i].text} - {authors[i].text}")

# Menyimpan hasil ke file
with open('hasil_scraping.txt', 'w', encoding='utf-8') as f:
    for i in range(len(quotes)):
        f.write(f"{i+1}. {quotes[i].text} - {authors[i].text}\n")
        
print("\nData berhasil disimpan ke hasil_scraping.txt")