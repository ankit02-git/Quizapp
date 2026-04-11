from config import config

try:
    from twilio.rest import Client
except:
    Client = None


class NotificationTool:

    def __init__(self):
        if Client and config.TWILIO_ACCOUNT_SID:
            self.client = Client(
                config.TWILIO_ACCOUNT_SID,
                config.TWILIO_AUTH_TOKEN
            )
        else:
            self.client = None

    def send_whatsapp(self, phone: str, message: str):
        if not self.client:
            print(f"[MOCK WhatsApp] {phone}: {message}")
            return True

        try:
            self.client.messages.create(
                body=message,
                from_=f"whatsapp:{config.TWILIO_PHONE}",
                to=f"whatsapp:{phone}"
            )
            return True
        except Exception as e:
            print("Twilio Error:", e)
            return False