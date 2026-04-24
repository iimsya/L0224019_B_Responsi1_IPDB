from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import requests
import psycopg2


API_URL = "http://host.docker.internal:8000/articles"

DB_CONFIG = {
    "host": "host.docker.internal",
    "database": "ipbd_wired_db",
    "user": "ipbd_wired_user",
    "password": "ipbd_wired_password",
    "port": 5434
}


def clean_author(author):
    if not author:
        return "Unknown"

    author = author.strip()

    if author.lower().startswith("by "):
        author = author[3:].strip()

    return author


def parse_scraped_at(scraped_at):
    try:
        return datetime.fromisoformat(scraped_at)
    except:
        return datetime.now()


def fetch_transform_store():
    response = requests.get(API_URL)
    response.raise_for_status()

    articles = response.json()["articles"]

    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()

    for article in articles:
        title = article.get("title", "").strip()
        url = article.get("url", "").strip()
        description = article.get("description", "").strip()
        author = clean_author(article.get("author", "Unknown"))
        scraped_at = parse_scraped_at(article.get("scraped_at", ""))
        source = article.get("source", "Wired.com").strip()

        if not title or not url:
            continue

        cur.execute("""
            INSERT INTO wired_articles
                (title, url, description, author, scraped_at, source)
            VALUES
                (%s, %s, %s, %s, %s, %s)
            ON CONFLICT (url) DO NOTHING;
        """, (
            title,
            url,
            description,
            author,
            scraped_at,
            source
        ))

    conn.commit()
    cur.close()
    conn.close()


with DAG(
    dag_id="wired_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule_interval="@daily",
    catchup=False,
    tags=["responsi", "ipbd", "wired"]
) as dag:

    fetch_transform_store_task = PythonOperator(
        task_id="fetch_transform_store",
        python_callable=fetch_transform_store
    )