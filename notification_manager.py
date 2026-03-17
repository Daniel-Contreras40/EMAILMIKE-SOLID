class NotificationManager:

    def __init__(self, service):
        self.service = service

    def notify(self, recipient, subject, body):
        self.service.send(recipient, subject, body)