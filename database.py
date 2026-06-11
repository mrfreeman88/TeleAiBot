import sqlite3

conn = sqlite3.connect(
    "bot.db",
    check_same_thread=False
)

cursor = conn.cursor()

# =========================
# memory table
# =========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS memory (

    user_guid TEXT,
    role TEXT,
    content TEXT

)
""")

conn.commit()

# =========================
# save memory
# =========================

def save_memory(user_guid, role, content):

    cursor.execute("""
    INSERT INTO memory
    VALUES (?, ?, ?)
    """, (user_guid, role, content))

    conn.commit()

# =========================
# get memory
# =========================

def get_memory(user_guid):

    cursor.execute("""
    SELECT role, content
    FROM memory
    WHERE user_guid=?
    ORDER BY rowid DESC
    LIMIT 10
    """, (user_guid,))

    rows = cursor.fetchall()

    rows.reverse()

    messages = []

    for role, content in rows:

        messages.append({
            "role": role,
            "content": content
        })

    return messages