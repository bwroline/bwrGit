
from bs4 import BeautifulSoup

with open('index.html', 'r') as file:
    html_cont = file.read()
b_soup = BeautifulSoup(html_cont, 'lxml')
bwr0 = b_soup.find('a', attrs={"name": "bwr"})
bwr1 = b_soup.find('a', attrs={"name": "shd"})
bwr2 = b_soup.find('a', attrs={"name": "ghl"})
bwr3 = b_soup.find('a', attrs={"name": "egb"})
bwr4 = b_soup.find('a', attrs={"name": "btg"})
