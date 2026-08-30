from notification_service import Notification
from configurations import Whatsappconfig
class WhatsappNotification(Notification):
     def __init__(self,message:str,config:Whatsappconfig):
            super().__init__(message)
            self.config = config
     def send_notification(self,recipient):
        print(f"send whatsapp notification to {recipient} : ",self.message)