from database import get_connection

def get_all_members():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM members").fetchall()
    conn.close()
    return [dict(row) for row in rows]

def get_member_by_id(member_id: int):
    conn = get_connection()
    row = conn.execute("SELECT * FROM members WHERE id = ?", (member_id,)).fetchone()
    conn.close()
    return dict(row) if row else None

def create_member(data: dict):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO members (full_name, phone, subscription_type, start_date, price) VALUES (?, ?, ?, ?, ?)",
        (data["full_name"], data["phone"], data["subscription_type"], data["start_date"], data["price"])
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return new_id

def update_member(member_id: int, data: dict):
    conn = get_connection()
    conn.execute(
        "UPDATE members SET full_name = ?, phone = ?, subscription_type = ?, start_date = ?, price = ? WHERE id = ?",
        (data["full_name"], data["phone"], data["subscription_type"], data["start_date"], data["price"], member_id)
    )
    conn.commit()
    conn.close()

def delete_member(member_id: int):
    conn = get_connection()
    conn.execute("DELETE FROM members WHERE id = ?", (member_id,))
    conn.commit()
    conn.close()