from sms_provider import SMSProvider
class TwilioProvider(SMSProvider):

    def send(self, recipient, message):
        print(f"Sending SMS using Twilio to {recipient}: {message}")