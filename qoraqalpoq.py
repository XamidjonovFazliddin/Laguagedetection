from bs4 import BeautifulSoup
import requests

url_name = "https://kaa.wikipedia.org/wiki/Qaraqalpaq_tili"

response = requests.get(url_name)
soup = BeautifulSoup(response.content, 'html.parser')
context = soup.find('div', class_="mw-content-ltr mw-parser-output")
p = context.find('p')
p_text = p.get_text(strip=True)

with open('qoraqalpoqcha_matn.pht', 'w', encoding='utf-8') as f:
    f.write(p_text)
