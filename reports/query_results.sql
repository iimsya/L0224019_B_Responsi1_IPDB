-- 1. Tampilkan judul artikel dan nama author yang sudah dibersihkan dari kata "By"
SELECT
    title,
    TRIM(REGEXP_REPLACE(author, '^By\s*', '', 'i')) AS clean_author
FROM wired_articles;

-- 2. Tampilkan 3 nama penulis yang paling sering muncul
SELECT
    TRIM(REGEXP_REPLACE(author, '^By\s*', '', 'i')) AS clean_author,
    COUNT(*) AS total_articles
FROM wired_articles
GROUP BY clean_author
ORDER BY total_articles DESC
LIMIT 3;

-- 3. Cari artikel yang mengandung kata kunci "AI", "Climate", atau "Security"
SELECT
    title,
    description,
    author,
    url
FROM wired_articles
WHERE
    title ILIKE '%AI%'
    OR title ILIKE '%Climate%'
    OR title ILIKE '%Security%'
    OR description ILIKE '%AI%'
    OR description ILIKE '%Climate%'
    OR description ILIKE '%Security%';
