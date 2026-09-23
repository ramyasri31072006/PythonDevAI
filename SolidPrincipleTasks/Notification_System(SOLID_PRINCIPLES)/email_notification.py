from notification_service import Notification
from configurations import Emailconfig
from attachment_suported import attachment

class EmailNotification(Notification,attachment):
    def __init__(self,message:str,config:Emailconfig):
         super().__init__(message)
         self.config = config
         self.attachments =[]
    def AddAttachment(self, attachment):
          self.attachments.append(attachment)
    def send_notification(self,recipient):
         print(f"Sending Email to {recipient} : ",self.message)
         for attach in self.attachments:
              print("Attachments:",attach)