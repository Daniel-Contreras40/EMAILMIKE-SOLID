import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email_service import EmailService

class SMTPEmailService(EmailService):

    def __init__(self, config):
        self.config = config

    def send(self, recipient, subject, body):

        msg = MIMEMultipart()
        msg['From'] = self.config.user
        msg['To'] = recipient
        msg['Subject'] = subject

        msg.attach(MIMEText(body, 'plain'))

        print("Simulando conexión al servidor SMTP...")
        print(f"Correo enviado a {recipient} con asunto: {subject}")
        return

        print(f"Correo enviado a {recipient}")