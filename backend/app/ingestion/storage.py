
from pathlib import Path

from backend.app.db.connection import get_db_connection


# ==================================================
# SAVE DOCUMENT
# ==================================================

def save_document(filename, file_hash, file_path):
    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO documents (filename, file_hash, file_path)
                VALUES (%s, %s, %s)
                RETURNING id;
                """,
                (filename, file_hash, file_path)
            )

            document_id = cursor.fetchone()[0]

        connection.commit()
        return document_id

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


# ==================================================
# CHECK DUPLICATE DOCUMENT
# ==================================================

def get_document_by_hash(file_hash):
    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT id, filename
                FROM documents
                WHERE file_hash = %s;
                """,
                (file_hash,)
            )

            row = cursor.fetchone()

        if row:
            return {
                "document_id": row[0],
                "filename": row[1]
            }

        return None

    finally:
        connection.close()


# ==================================================
# SAVE DOCUMENT CHUNKS AND EMBEDDINGS
# ==================================================

def save_chunks(document_id, chunks, embeddings):

    if len(chunks) != len(embeddings):
        raise ValueError(
            "Number of chunks and embeddings must match."
        )

    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:

            for chunk, embedding in zip(chunks, embeddings):
                cursor.execute(
                    """
                    INSERT INTO document_chunks
                    (document_id, content, page_number, embedding)
                    VALUES (%s, %s, %s, %s);
                    """,
                    (
                        document_id,
                        chunk["text"],
                        chunk["page"],
                        embedding
                    )
                )

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


# ==================================================
# LIST UPLOADED DOCUMENTS
# ==================================================

def list_documents():
    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT id, filename, created_at
                FROM documents
                ORDER BY created_at DESC;
                """
            )

            rows = cursor.fetchall()

        return [
            {
                "document_id": row[0],
                "filename": row[1],
                "uploaded_at": row[2]
            }
            for row in rows
        ]

    finally:
        connection.close()


# ==================================================
# DOCUMENT STATISTICS
# ==================================================

def get_document_statistics():
    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:

            cursor.execute("SELECT COUNT(*) FROM documents;")
            total_documents = cursor.fetchone()[0]

            cursor.execute("SELECT COUNT(*) FROM document_chunks;")
            total_chunks = cursor.fetchone()[0]

            cursor.execute(
                """
                SELECT COUNT(*)
                FROM document_chunks
                WHERE embedding IS NOT NULL;
                """
            )

            embedded_chunks = cursor.fetchone()[0]

        return {
            "total_documents": total_documents,
            "total_chunks": total_chunks,
            "embedded_chunks": embedded_chunks,
            "embedding_dimensions": 3072
        }

    finally:
        connection.close()


# ==================================================
# DELETE DOCUMENT, CHUNKS AND ORIGINAL PDF
# ==================================================

def delete_document(document_id):
    connection = get_db_connection()
    file_path = None

    try:
        with connection.cursor() as cursor:

            # Find document and its stored PDF path
            cursor.execute(
                """
                SELECT file_path
                FROM documents
                WHERE id = %s
                FOR UPDATE;
                """,
                (document_id,)
            )

            document = cursor.fetchone()

            if not document:
                return False

            file_path = document[0]

            # Delete associated chunks
            cursor.execute(
                """
                DELETE FROM document_chunks
                WHERE document_id = %s;
                """,
                (document_id,)
            )

            # Delete document record
            cursor.execute(
                """
                DELETE FROM documents
                WHERE id = %s;
                """,
                (document_id,)
            )

        # Commit database changes
        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()

    # Remove original PDF after successful database deletion
    if file_path:
        Path(file_path).unlink(missing_ok=True)

    return True
