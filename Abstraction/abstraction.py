class NotificationService:
    def send(self, message, recipient):
        raise NotImplementedError("Subclasses must implement the send() method.")


# Implementation Details 1
class EmailService(NotificationService):
    def send(self, message, recipient):
        # Connect to SMTP Server, set headers, authenticate, etc
        print(f"Sending Email to {recipient}: {message}")


# Implementation Details 2
class SmsService(NotificationService):
    def send(self, message, recipient):
        # Connect to SMS Gateway, handle API tokens, etc
        print(f"Sending SMS to {recipient}: {message}")


if __name__ == "__main__":
    email_notifier = EmailService()
    sms_notifier = SmsService()

    email_notifier.send("Your OTP is 123456", "kyawkyaw@example.com")
    sms_notifier.send("Your OTP is 123456", "09123456789")
