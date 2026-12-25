from urllib.request import urlopen
from bs4 import BeautifulSoup

try:
    url = "http://www.baidu.com"

    with urlopen(url) as response:
        html_content = response.read().decode("utf-8")

    soup = BeautifulSoup(html_content, "html.parser")
    text = soup.get_text()
    print(text)

except Exception as e:
    print(f"发生错误：{e}")
