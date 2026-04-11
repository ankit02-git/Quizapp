import sys
import os

# --- ADD THIS TO FIX THE IDE "PLAY BUTTON" ERROR ---
# This forces Python to look at the 'backend' folder as the root
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# ---------------------------------------------------

from database.connection import get_connection

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    # 1. Create the doctors table
    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS doctors (
                                                          id INTEGER PRIMARY KEY AUTOINCREMENT,
                                                          name TEXT,
                                                          specialty TEXT,
                                                          hospital TEXT,
                                                          location TEXT,
                                                          distance_km INTEGER,
                                                          fee INTEGER,
                                                          availability TEXT
                   )
                   """)

    # 2. Create the reminders table
    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS reminders (
                                                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                                                            medicine TEXT,
                                                            dosage TEXT,
                                                            time TEXT
                   )
                   """)

    # 3. Clear old data and insert fresh sample data
    cursor.execute("DELETE FROM doctors")

    doctors = [
        ("Dr. Sharma", "General Physician", "PHC Rampur", "Rampur", 3, 0, "10 AM - 2 PM"),
        ("Dr. Patel", "General Physician", "Private Clinic", "Rampur", 5, 200, "4 PM - 8 PM"),
        ("Dr. Gupta", "Cardiologist", "District Hospital", "Lucknow", 15, 0, "9 AM - 1 PM"),
    ]

    cursor.executemany("""
                       INSERT INTO doctors (name, specialty, hospital, location, distance_km, fee, availability)
                       VALUES (?, ?, ?, ?, ?, ?, ?)
                       """, doctors)

    # 4. Save and close
    conn.commit()
    conn.close()

    print("✅ Database initialized! 'doctors' and 'reminders' tables are ready.")

if __name__ == "__main__":
    init_db()