from database.connection import get_connection


def find_doctors(location: str, specialty: str = "General Physician"):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
            SELECT * FROM doctors
            WHERE location LIKE ? \
            """

    cursor.execute(query, (f"%{location}%",))
    results = cursor.fetchall()

    conn.close()

    return [dict(row) for row in results]