from notification_service import Notification
from configurations import Slackconfig
class SlackNotification(Notification):
    def __init__(self,message:str,config:Slackconfig):
        super().__init__(message)
        self.config = config
    def send_notification(self,recipient):
        print(f"slack notification to {recipient} : ",self.message)