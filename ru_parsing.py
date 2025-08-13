from bs4 import BeautifulSoup
import requests

url_name = "https://www.gazeta.ru/politics/2025/08/12/21521162.shtml"

response = requests.get(url_name)
soup = BeautifulSoup(response.content, 'html.parser')
context = soup.find('div', class_="b_article-text")
p_text = " ".join([p.get_text(strip=True) for p in context.find_all('p')])

with open("ruscha_matn.pht", 'w', encoding='utf-8') as f:
    f.write(p_text)


