from bs4 import BeautifulSoup
import requests

url_name = "https://kun.uz/news/2025/08/12/central-asian-university-xalqaro-vasiylik-kengashi-tashkil-etilganini-elon-qiladi"

response = requests.get(url_name)
soup = BeautifulSoup(response.content, 'html.parser')
context = soup.find('div', class_="news-inner__content-page")
p_text = " ".join([p.get_text(strip=True) for p in context.find_all('p')])

with open("o'zbekcha_matn.pht", "w", encoding="utf-8") as f:
    f.write(p_text)

print("Fayl saqlandi: o'zbekcha_matn.pht")

