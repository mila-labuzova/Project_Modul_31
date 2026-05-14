from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Response
from django.core.mail import send_mail
from django.conf import settings


# отправка уведомлений при добавлении откликов
@receiver(post_save, sender=Response)
def new_response(sender, instance, created, **kwargs):
    if created:
        email = instance.ad.author.email
        html_content = (
            f'<p>Привет, {instance.ad.author.username}!</p>'
            '<p>Вы получили новый отклик на Ваше объявление</p>'
            f'<a href="http://127.0.0.1:8000/ad/{instance.ad.id}">{instance.ad.title}</a>'
        )
        send_mail(
            subject='Новый отклик на Ваше объявление',
            message=(f'Вы получили новый отклик на Ваше объявление'),
            html_message=html_content,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[email],
        )