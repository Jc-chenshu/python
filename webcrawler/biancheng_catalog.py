import requests
import bs4

baseurl = "https://c.biancheng.net"
url = "https://c.biancheng.net/cplus/"


def fetch_page(url):
    """通用页面获取函数"""
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        soup = bs4.BeautifulSoup(response.content, "html.parser")
        return soup
    except requests.exceptions.RequestException as e:
        print(f"请求失败: {url}, 错误: {e}")
        return None
    finally:
        if "response" in locals():
            response.close()


def get_t2(url):
    """获取并打印二级标题"""
    soup = fetch_page(url)
    if soup is None:
        return

    t2_items = soup.select("#contents dd")
    for item in t2_items:
        span_elem = item.select_one("span")
        a_elem = item.select_one("a")

        if span_elem and a_elem:
            number = span_elem.text.strip()
            text = a_elem.text.strip()
            href = a_elem.get("href")
            if href:
                print(f"{number} {text} - {baseurl + href}")


# 主程序
soup = fetch_page(url)
if soup:
    # 解析一级标题
    t1 = soup.select("#contents dd")
    for t in t1:
        span_elem = t.select_one("span")
        a_elem = t.select_one("a")

        if span_elem and a_elem:
            number = span_elem.text.strip()
            text = a_elem.text.strip()
            href = a_elem.get("href")
            if href:
                print(f"{number} {text}")
                get_t2(baseurl + href)
