from bs4 import BeautifulSoup
import requests

url_name = "https://azattyq-ruhy.kz/incidents/94075-shymkentte-er-adam-kopirden-ku-lap-ketti"

response = requests.get(url_name)
soup = BeautifulSoup(response.content, 'html.parser')
context = soup.find('div', class_="news__text lg-mb-20")
p_text = " ".join([p.get_text(strip=True) for p in context.find_all('p')])

with open('qozoqcha_matn.pht', 'w', encoding='utf-8') as f:
    f.write(p_text)
