from email_notification import EmailNotification
from sms_notification import SMSNotification
from push_notification import PushNotification
from slack_notification import SlackNotification
from whatsapp_notification import WhatsappNotification
from twilio_provider import TwilioProvider
from aws_provider import AWSProvider
from configurations import (
    Emailconfig,
    SMSconfig,
    Pushconfig,
    Slackconfig,
    Whatsappconfig
)


def main():

    # Email Configuration
    email_config = Emailconfig(
        smtp_host="smtp.gmail.com",
        smtp_port=587,
        username="myemail@gmail.com",
        password="password",
        from_email="myemail@gmail.com"
    )

    # SMS Configuration
    sms_config = SMSconfig(
        provider="Twilio",
        api_key="api_key",
        api_secret="api_secret",
        sender_id="+123456789"
    )

    # Push Configuration
    push_config = Pushconfig(
        provider="Firebase",
        project_id="my-project",
        credentials_path="/path/firebase.json"
    )

    # Slack Configuration
    slack_config = Slackconfig(
        webhook_url="webhook-url",
        default_channel="#alerts"
    )

    # WhatsApp Configuration
    whatsapp_config = Whatsappconfig(
        access_token="access-token",
        business_account_id="business-id",
        phone_number_id="phone-id",
        api_base_url="api-url"
    )

    aws = AWSProvider()
    twilio = TwilioProvider()

    # Create notification objects
    n1 = EmailNotification("Invoice Genarated", email_config)
    # n2 = SMSNotification("Your OTP is 123456", sms_config)
    n3 = PushNotification("Good Morning", push_config)
    n4 = SlackNotification("Good Morning", slack_config)
    n5 = WhatsappNotification("Good Morning", whatsapp_config)

    n6 = SMSNotification("Your OTP is 123456",sms_config,aws)
    n7 = SMSNotification("Your OTP is 123456",sms_config,twilio)


    # Send notifications
    n1.AddAttachment("Invoice.pdf")
    n1.send_notification("+123456789")
   
    # n2.send_notification("+123456789")

    n3.send_notification("+123456789")
    n4.send_notification("+123456789")
    n5.send_notification("+123456789")


if __name__ == "__main__":
    main()