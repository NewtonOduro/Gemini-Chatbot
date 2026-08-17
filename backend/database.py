import sqlite3
from pathlib import Path


DATABASE = Path(__file__).resolve().parent.parent / "chatbot.db"


def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def init_database():
    connection = get_connection()

    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    connection.commit()
    connection.close()


def save_message(role, content):
    connection = get_connection()

    connection.execute(
        """
        INSERT INTO messages (role, content)
        VALUES (?, ?)
        """,
        (role, content),
    )

    connection.commit()
    connection.close()


def get_messages():
    connection = get_connection()

    rows = connection.execute(
        """
        SELECT id, role, content, created_at
        FROM messages
        ORDER BY id ASC
        """
    ).fetchall()

    connection.close()

    return [dict(row) for row in rows]




# import sqlite3
# from pathlib import Path


# DATABASE = Path(__file__).resolve().parent.parent / "chatbot.db"


# def get_connection():
#     connection = sqlite3.connect(DATABASE)
#     connection.row_factory = sqlite3.Row
#     return connection


# def init_database():
#     connection = get_connection()

#     connection.execute(
#         """
#         CREATE TABLE IF NOT EXISTS messages (
#             id INTEGER PRIMARY KEY AUTOINCREMENT,
#             role TEXT NOT NULL,
#             content TEXT NOT NULL,
#             created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
#         )
#         """
#     )

#     connection.commit()
#     connection.close()


# def save_message(role, content):
#     connection = get_connection()

#     connection.execute(
#         """
#         INSERT INTO messages (role, content)
#         VALUES (?, ?)
#         """,
#         (role, content),
#     )

#     connection.commit()
#     connection.close()


# def get_messages():
#     connection = get_connection()

#     rows = connection.execute(
#         """
#         SELECT id, role, content, created_at
#         FROM messages
#         ORDER BY id ASC
#         """
#     ).fetchall()

#     connection.close()

#     return [dict(row) for row in rows]