import time
import json
import os
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager


URL = "https://www.wired.com/"
OUTPUT_FILE = "data/wired_articles.json"


def setup_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    return webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )


def scroll_page(driver, scroll_count=12):
    for _ in range(scroll_count):
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)


def normalize_author(author):
    author = author.strip()

    if not author:
        return "By Unknown"

    if author.upper().startswith("BY "):
        author = author[3:].strip()

    return "By " + author


def get_article_details(driver, url):
    author = "By Unknown"
    description = ""

    try:
        driver.execute_script("window.open(arguments[0]);", url)
        driver.switch_to.window(driver.window_handles[-1])
        time.sleep(2)

        try:
            author_elem = driver.find_element(
                By.XPATH,
                "//a[contains(@href, '/author/') or contains(@class, 'byline__name-link') or contains(@class, 'byline__name')]"
            )
            raw_author = author_elem.text.strip()

            if not raw_author:
                href = author_elem.get_attribute("href")
                author_slug = href.rstrip("/").split("/")[-1]
                raw_author = author_slug.replace("-", " ").title()

            author = normalize_author(raw_author)

        except:
            author = "By Unknown"

        try:
            desc_elem = driver.find_element(By.XPATH, "//meta[@name='description']")
            description = desc_elem.get_attribute("content").strip()
        except:
            description = ""

        driver.close()
        driver.switch_to.window(driver.window_handles[0])

    except:
        try:
            driver.close()
            driver.switch_to.window(driver.window_handles[0])
        except:
            pass

    return author, description


def scrape_articles():
    driver = setup_driver()
    driver.get(URL)

    time.sleep(5)
    scroll_page(driver, 12)

    links = driver.find_elements(By.XPATH, "//a[contains(@href, '/story/')]")

    data = []
    seen = set()

    for link in links:
        try:
            url = link.get_attribute("href")
            title = link.text.strip()

            if not url or not title:
                continue

            if url in seen:
                continue

            seen.add(url)

            author, description = get_article_details(driver, url)

            data.append({
                "title": title,
                "url": url,
                "description": description,
                "author": author,
                "scraped_at": datetime.now().isoformat(),
                "source": "Wired.com"
            })

            print(f"[{len(data)}] {title} - {author}")

            if len(data) >= 60:
                break

        except:
            continue

    driver.quit()

    print(f"Total articles: {len(data)}")
    return data


def save_to_json(data):
    os.makedirs("data", exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"Data saved to {OUTPUT_FILE}")


def main():
    articles = scrape_articles()
    save_to_json(articles)


if __name__ == "__main__":
    main()