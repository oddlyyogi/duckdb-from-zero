-- Vector search over the reviews, in an in-memory session:
-- HNSW indexes on disk are still experimental, so every session
-- builds its own index over the read-only shop database.
ATTACH 'shopduck.duckdb' AS shop (READ_ONLY);
LOAD vss;

-- A TOY embedding, not a real model: seven topics plus complaints,
-- each a count of a few words. Real embeddings come from a model.
CREATE MACRO toy_embed(t) AS [
  len(regexp_extract_all(lower(t), 'broke|crack|leak|faulty')),
  len(regexp_extract_all(lower(t), 'arriv|deliver|parcel|late')),
  len(regexp_extract_all(lower(t), 'price|expensive|cheap|cost')),
  len(regexp_extract_all(lower(t), 'kids|gift|love\b')),
  len(regexp_extract_all(lower(t), 'lovely|colou?r|shelf|pretty')),
  len(regexp_extract_all(lower(t), 'small|size|tiny|huge')),
  len(regexp_extract_all(lower(t), 'solid|works|sturdy|great')),
  len(regexp_extract_all(lower(t), 'ages|late|broke|off\b|too |never'))
]::FLOAT[8];

CREATE TABLE review_vecs AS
SELECT review_id, toy_embed(title || ' ' || body) AS emb
FROM shop.reviews;

CREATE INDEX review_hnsw ON review_vecs USING HNSW (emb)
WITH (metric = 'cosine');

-- shop first, so the full-text index of the reviews is found
SET search_path = 'shop.main,memory.main';

-- hybrid ranking, a formula of our own: half the keyword score
-- (scaled to 0..1) plus half the vector closeness
CREATE MACRO memory.hybrid(q) AS TABLE
SELECT review_id, name AS product, title, round(kw, 2) AS keyword,
       round(vec, 2) AS vector, round(0.5 * kw + 0.5 * vec, 2) AS hybrid
FROM (SELECT review_id, product_id, title,
             coalesce(bm25 / max(bm25) OVER (), 0) AS kw,
             1 - array_cosine_distance(emb, toy_embed(q)) AS vec
      FROM (SELECT *, fts_main_reviews.match_bm25(review_id, q) AS bm25
            FROM reviews)
      JOIN review_vecs USING (review_id))
JOIN products USING (product_id)
ORDER BY hybrid DESC, review_id
LIMIT 5;
