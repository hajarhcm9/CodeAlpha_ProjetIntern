import requests
import re

def scrape_title(url):
    response = requests.get(url)
    html = response.text

    title = re.search(r"<title>(.*?)</title>", html)
    if title:
        print("📌 Page Title:", title.group(1))
        with open("title.txt", "w") as f:
            f.write(title.group(1))
    else:
        print("❌ No title found.")

if __name__ == "__main__":
    link = input("Enter URL: ")
    scrape_title(link)
