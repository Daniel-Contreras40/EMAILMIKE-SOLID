from abc import ABC, abstractmethod

class EmailService(ABC):

    @abstractmethod
    def send(self, recipient, subject, body):
        pass