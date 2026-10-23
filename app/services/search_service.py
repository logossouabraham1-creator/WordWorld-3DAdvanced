from app.database.database import get_connection


def search_subjects(query: str, limit: int = 20):
    query = query.strip()

    if not query:
        return []

    normalized_query = query.casefold()

    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT
                subjects.id,
                subjects.name,
                subjects.slug,
                subjects.category,
                subjects.overview,

                CASE
                    WHEN LOWER(subjects.name) = LOWER(?)
                        THEN 1

                    WHEN LOWER(subjects.name) LIKE LOWER(?) 
                        THEN 2

                    WHEN EXISTS (
                        SELECT 1
                        FROM search_terms
                        WHERE search_terms.subject_id = subjects.id
                        AND LOWER(search_terms.term) = LOWER(?)
                    )
                        THEN 3

                    WHEN EXISTS (
                        SELECT 1
                        FROM search_terms
                        WHERE search_terms.subject_id = subjects.id
                        AND LOWER(search_terms.term) LIKE LOWER(?)
                    )
                        THEN 4

                    ELSE 5
                END AS relevance

            FROM subjects

            WHERE
                LOWER(subjects.name) LIKE LOWER(?)

                OR EXISTS (
                    SELECT 1
                    FROM search_terms
                    WHERE search_terms.subject_id = subjects.id
                    AND LOWER(search_terms.term) LIKE LOWER(?)
                )

            ORDER BY relevance ASC, subjects.name ASC

            LIMIT ?
            """,
            (
                normalized_query,
                normalized_query + "%",
                normalized_query,
                normalized_query + "%",
                "%" + normalized_query + "%",
                "%" + normalized_query + "%",
                limit,
            ),
        ).fetchall()

    return [dict(row) for row in rows]


def get_subject_by_slug(slug: str):
    with get_connection() as connection:
        row = connection.execute(
            """
            SELECT id, name, slug, category, overview
            FROM subjects
            WHERE slug = ?
            """,
            (slug,),
        ).fetchone()

    return dict(row) if row else None