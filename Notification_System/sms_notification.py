from notification_service import Notification
from configurations import SMSconfig
from sms_provider import SMSProvider
class SMSNotification(Notification):
    def __init__(self,message:str,config:SMSconfig,provider:SMSProvider):
        super().__init__(message)
        self.config = config
        self.provider = provider
    def send_notification(self,recipient):
        # print("sending SMS ",self.message)
        self.provider.send(recipient,self.message)