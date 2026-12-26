
from backend.app.db.connection import get_db_connection


def search_similar_chunks(query_embedding, limit=3):
    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT
                    content,
                    page_number,
                    document_id,
                    embedding <=> %s::vector AS distance
                FROM document_chunks
                WHERE embedding IS NOT NULL
                ORDER BY embedding <=> %s::vector
                LIMIT %s;
                """,
                (
                    str(query_embedding),
                    str(query_embedding),
                    limit
                )
            )

            results = cursor.fetchall()

            # Keep only relevant chunks
            results = [
                row for row in results
                if float(row[3]) <= 0.35
            ]

        return [
            {
                "content": row[0],
                "page": row[1],
                "document_id": row[2],
                "distance": float(row[3])
            }
            for row in results
        ]

    finally:
        connection.close()
