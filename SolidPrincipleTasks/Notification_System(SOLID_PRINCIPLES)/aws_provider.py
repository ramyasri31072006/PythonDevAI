from sms_provider import SMSProvider
class AWSProvider(SMSProvider):

    def send(self, recipient, message):
        print(f"Sending SMS using AWS SNS to {recipient}: {message}")