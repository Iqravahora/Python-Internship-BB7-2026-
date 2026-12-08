from bs4 import BeautifulSoup
import requests

url = "https://example.com"


headers = {"User-Agent": "Mozilla/5.0"}
response = requests.get(url, headers=headers)

print("Status:", response.status_code)

soup = BeautifulSoup(response.text, "html.parser")


title_text = soup.title.text
print("Title:", title_text)

link_tag = soup.find("a")

if link_tag:
    print("Link URL:", link_tag.get("href"))
else:
    print("Link not found:")
    all_links = soup.find_all("a")
    for link in all_links:
        print(link.get("href"))
        