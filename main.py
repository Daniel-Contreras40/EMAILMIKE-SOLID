from smtp_config import SMTPConfig
from smtp_email_service import SMTPEmailService
from notification_manager import NotificationManager

# Configuración
config = SMTPConfig(
    "smtp.gmail.com",
    587,
    "tu_usuario@gmail.com",
    "tu_app_password"
)

# Servicio
email_service = SMTPEmailService(config)

# Manager
manager = NotificationManager(email_service)

# Envío
manager.notify(
    "alumno_prueba@gmail.com",
    "Prueba SOLID",
    "Este es un correo refactorizado con SOLID"
)