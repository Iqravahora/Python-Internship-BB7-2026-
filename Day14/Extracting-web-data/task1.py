from bs4 import BeautifulSoup

html_menu = """
<ul class="nav-links">
    <li><a href="/home">Home</a></li>
    <li><a href="/about">About Us</a></li>
    <li><a href="/contact">Contact</a></li>
</ul>
"""

# 1. HTML ne Soup ma Feravo
soup = BeautifulSoup(html_menu, "html.parser")

# 2. Badha <a> tag Shodho
all_links = soup.find_all("a")

# 3. Dare Link nu Destination Kadho
for link in all_links:
    print(link.get("href"))
    