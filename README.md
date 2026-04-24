# Wired Pipeline - Responsi IPBD

Pipeline:
Selenium -> JSON -> FastAPI -> Airflow DAG -> PostgreSQL -> SQL Reporting

## Komponen
- Scraper Selenium untuk mengambil artikel dari Wired.com
- Storage awal dalam `data/wired_articles.json`
- FastAPI endpoint `GET /articles`
- Airflow DAG untuk mengambil data dari API, transformasi, dan insert ke PostgreSQL
- Query SQL reporting

## Cara awal menjalankan PostgreSQL
```bash
docker compose up -d
```

## Cek PostgreSQL
```bash
docker exec -it wired_postgres psql -U wired_user -d wired_db
```
