from notification_service import Notification
from configurations import Pushconfig
class PushNotification(Notification):
    def __init__(self,message:str,config:Pushconfig):
      super().__init__(message)
      self.config = config

    def send_notification(self,recipient):
        print(f"push notification to {recipient} : ",self.message)