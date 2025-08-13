from bs4 import BeautifulSoup
import requests

url_name = "https://www.theguardian.com/world/2025/aug/12/south-korean-court-orders-arrest-of-impeached-former-president-wife-kim-keon-hee"

response = requests.get(url_name)
soup = BeautifulSoup(response.content, 'html.parser')
context = soup.find('div', class_="article-body-commercial-selector article-body-viewer-selector dcr-11jq3zt")
p_text = " ".join([p.get_text(strip=True) for p in context.find_all('p')])

with open("inglizcha_matn.pht", 'w', encoding='utf-8') as f:
    f.write(p_text)









