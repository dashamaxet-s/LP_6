import psycopg
from app.domain.models import Item


class PostgresItemRepository:
    def __init__(self, dsn: str, timeout: float = 5.0) -> None:
        self._dsn = dsn
        self._timeout = timeout
        self._init_schema()

    def _connect(self) -> psycopg.Connection:
        return psycopg.connect(self._dsn, connect_timeout=int(self._timeout))

    def _init_schema(self) -> None:
        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    CREATE TABLE IF NOT EXISTS items (
                        id TEXT PRIMARY KEY,
                        name TEXT NOT NULL,
                        description TEXT NOT NULL DEFAULT ''
                    )
                    """
                )
            conn.commit()

    def save(self, item: Item) -> None:
        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO items (id, name, description)
                    VALUES (%s, %s, %s)
                    ON CONFLICT (id) DO UPDATE
                    SET name = EXCLUDED.name,
                        description = EXCLUDED.description
                    """,
                    (item.id, item.name, item.description),
                )
            conn.commit()

    def get(self, item_id: str) -> Item | None:
        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "SELECT id, name, description FROM items WHERE id = %s",
                    (item_id,),
                )
                row = cur.fetchone()
        if row is None:
            return None
        return Item(id=row[0], name=row[1], description=row[2])