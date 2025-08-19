import requests
import re

def scrape_title(url, output_file):
    response = requests.get(url)
    html = response.text

    match = re.search(r"<title>(.*?)</title>", html, re.IGNORECASE)
    title = match.group(1) if match else "No title found"

    with open(output_file, "w") as f:
        f.write(title)

    print(f"Title saved: {title}")


scrape_title("https://www.codealpha.tech/", "title.txt")
