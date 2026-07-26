import json
import os
import urllib.request

import psycopg2
from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP
from pgvector.psycopg2 import register_vector

load_dotenv()

ORGANIZATION_ID = int(os.environ["ORGANIZATION_ID"])
OLLAMA_URL = os.environ["OLLAMA_URL"]
OLLAMA_EMBEDDING_MODEL = os.environ["OLLAMA_EMBEDDING_MODEL"]

MAX_LIMIT = 20

mcp = FastMCP("kb-mcp-server")


def get_connection():
    conn = psycopg2.connect(
        host=os.environ["PGHOST"],
        port=os.environ["PGPORT"],
        dbname=os.environ["PGDATABASE"],
        user=os.environ["PGUSER"],
        password=os.environ["PGPASSWORD"],
    )
    register_vector(conn)
    return conn


def embed(text: str) -> list[float]:
    """Embed text with the same model rag-mvp used on stored chunks -
    query and stored vectors must come from one model to be comparable."""
    req = urllib.request.Request(
        f"{OLLAMA_URL}/api/embeddings",
        data=json.dumps({"model": OLLAMA_EMBEDDING_MODEL, "prompt": text}).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req) as response:
        return json.loads(response.read())["embedding"]


@mcp.tool()
def search_knowledge_base(query: str, limit: int = 5) -> list[dict]:
    """Search this organization's knowledge base for document chunks relevant to a query.

    Returns up to `limit` chunks, each with its text, source document, and a
    relevance score, ordered most-relevant first.
    """
    limit = min(limit, MAX_LIMIT)
    query_embedding = embed(query)

    with get_connection() as conn, conn.cursor() as cur:
        cur.execute(
            """
            SELECT chunks.content,
                   documents.title,
                   1 - (chunks.embedding <=> %s::vector) AS score
            FROM chunks
            JOIN documents ON documents.id = chunks.document_id
            WHERE chunks.organization_id = %s
            ORDER BY chunks.embedding <=> %s::vector
            LIMIT %s
            """,
            (query_embedding, ORGANIZATION_ID, query_embedding, limit),
        )
        rows = cur.fetchall()

    return [
        {"content": content, "source": title, "score": round(score, 4)}
        for content, title, score in rows
    ]


@mcp.tool()
def list_documents() -> list[dict]:
    """List documents in this organization's knowledge base that are ready to search.

    Only includes documents that finished processing (chunked and embedded) -
    a pending or failed document has no searchable content yet.
    """
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute(
            """
            SELECT documents.id, documents.title, count(chunks.id) AS chunk_count
            FROM documents
            LEFT JOIN chunks ON chunks.document_id = documents.id
            WHERE documents.organization_id = %s AND documents.status = 'completed'
            GROUP BY documents.id, documents.title
            ORDER BY documents.title
            """,
            (ORGANIZATION_ID,),
        )
        rows = cur.fetchall()

    return [
        {"id": doc_id, "title": title, "chunk_count": chunk_count}
        for doc_id, title, chunk_count in rows
    ]


if __name__ == "__main__":
    mcp.run()
