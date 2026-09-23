from abc import ABC,abstractmethod
from dataclasses import dataclass

@dataclass
class Emailconfig:
    smtp_host: str
    smtp_port: int
    username: str
    password: str
    from_email: str

@dataclass
class SMSconfig:
    provider: str
    api_key: str
    api_secret: str
    sender_id: str

@dataclass
class Pushconfig:
    provider: str
    project_id: str
    credentials_path: str

@dataclass
class Whatsappconfig:
    access_token: str
    business_account_id: str
    phone_number_id: str
    api_base_url: str

@dataclass
class Slackconfig:
    webhook_url: str
    default_channel: str