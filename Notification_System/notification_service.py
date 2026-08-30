from abc import ABC,abstractmethod
class Notification(ABC):
    def __init__(self,message):
       
        self.message = message
        


    # def send_notification(self):
    #     if(self.type =="Email"):
    #         print("Send Email :",self.message)
    #     elif(self.type =="SMS"):
    #         print("Send SMS:",self.message)
    #     elif(self.type == "Push"):
    #         print("push notification:",self.message)



    @abstractmethod
    def send_notification(self,message:str,recipient):
        pass
