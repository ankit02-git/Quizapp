import json
from tools.llm import call_llm
from database.connection import get_connection
from tools.notification import NotificationTool


class MedicineAgent:

    def __init__(self):
        self.notifier = NotificationTool()

    def extract_medicines(self, message: str):
        prompt = f"""
Extract medicines from this text.

Return JSON:
[
  {{"name": "...", "dosage": "...", "time": "..."}}
]

Message: "{message}"

Example:
Paracetamol 500mg morning and night

Return ONLY JSON.
"""
        response = call_llm(prompt)

        try:
            return json.loads(response)
        except:
            return []

    def save_reminders(self, medicines):
        conn = get_connection()
        cursor = conn.cursor()

        for med in medicines:
            cursor.execute("""
                           INSERT INTO reminders (medicine, dosage, time)
                           VALUES (?, ?, ?)
                           """, (
                               med.get("name"),
                               med.get("dosage"),
                               med.get("time")
                           ))

        conn.commit()
        conn.close()

    def send_notifications(self, medicines):
        for med in medicines:
            message = f"""
🔔 Medicine Reminder

Take {med.get('name')}
Dosage: {med.get('dosage')}
Time: {med.get('time')}
"""
            self.notifier.send_whatsapp("+91XXXXXXXXXX", message)

    def process(self, message: str):
        medicines = self.extract_medicines(message)

        if not medicines:
            return "❌ Could not extract medicines. Please try again."

        self.save_reminders(medicines)
        self.send_notifications(medicines)

        return "✅ Medicine reminders set successfully!"