-- Full-text search over the product reviews.
-- incremental = 1: triggers keep the index current after every
-- insert and delete, so it never goes stale.
PRAGMA create_fts_index('reviews', 'review_id', 'title', 'body',
                        overwrite = 1, incremental = 1);

-- the five best matches for a search, with the product's name
CREATE OR REPLACE MACRO search_reviews(q) AS TABLE
SELECT review_id, p.name AS product, rating, title,
       round(score, 2) AS score
FROM (SELECT *, fts_main_reviews.match_bm25(review_id, q) AS score
      FROM reviews)
JOIN products p USING (product_id)
WHERE score IS NOT NULL
ORDER BY score DESC, review_id
LIMIT 5;
