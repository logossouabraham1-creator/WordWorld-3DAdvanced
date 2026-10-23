from app.database.database import get_connection


STARTER_SUBJECTS = [
    {
        "name": "Mars",
        "slug": "mars",
        "category": "Space & Astronomy",
        "overview": (
            "Mars is the fourth planet from the Sun. "
            "It is known for its reddish appearance, rocky surface, "
            "volcanoes, and evidence of ancient water."
        ),
        "search_terms": [
            "mars",
            "red planet",
            "planet mars",
        ],
    },
    {
        "name": "Earth",
        "slug": "earth",
        "category": "Space & Astronomy",
        "overview": (
            "Earth is the third planet from the Sun and the only "
            "planet currently known to support life. Its surface "
            "contains oceans, continents, and diverse ecosystems."
        ),
        "search_terms": [
            "earth",
            "planet earth",
            "the world",
        ],
    },
    {
        "name": "DNA",
        "slug": "dna",
        "category": "Human Body",
        "overview": (
            "DNA, or deoxyribonucleic acid, carries the genetic "
            "instructions used in the development and functioning "
            "of living organisms."
        ),
        "search_terms": [
            "dna",
            "deoxyribonucleic acid",
            "genetic material",
        ],
    },
    {
        "name": "African Elephant",
        "slug": "african-elephant",
        "category": "Nature & Life",
        "overview": (
            "The African elephant is a large land mammal native "
            "to sub-Saharan Africa. African elephants are known "
            "for their trunks, tusks, and complex social behaviour."
        ),
        "search_terms": [
            "african elephant",
            "elephant",
            "african elephants",
        ],
    },
    {
        "name": "Ancient Egyptian Civilization",
        "slug": "ancient-egyptian-civilization",
        "category": "History & Civilizations",
        "overview": (
            "Ancient Egyptian civilization developed along the "
            "Nile River and became known for its writing system, "
            "monumental architecture, political institutions, "
            "and religious traditions."
        ),
        "search_terms": [
            "ancient egypt",
            "ancient egyptian civilization",
            "egyptian civilization",
            "pharaohs",
        ],
    },
]


def seed_database():
    with get_connection() as connection:
        for subject in STARTER_SUBJECTS:
            connection.execute(
                """
                INSERT OR IGNORE INTO subjects (
                    name,
                    slug,
                    category,
                    overview
                )
                VALUES (?, ?, ?, ?)
                """,
                (
                    subject["name"],
                    subject["slug"],
                    subject["category"],
                    subject["overview"],
                ),
            )

            row = connection.execute(
                "SELECT id FROM subjects WHERE slug = ?",
                (subject["slug"],),
            ).fetchone()

            subject_id = row["id"]

            for term in subject["search_terms"]:
                connection.execute(
                    """
                    INSERT INTO search_terms (subject_id, term)
                    SELECT ?, ?
                    WHERE NOT EXISTS (
                        SELECT 1
                        FROM search_terms
                        WHERE subject_id = ? AND term = ?
                    )
                    """,
                    (
                        subject_id,
                        term,
                        subject_id,
                        term,
                    ),
                )

        connection.commit()