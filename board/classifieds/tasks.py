from celery import shared_task
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.conf import settings
from .models import Ad
import datetime
from django.utils import timezone
from django.contrib.auth.models import User


# ежедневная рассылка с новыми объявлениями
@shared_task
def daily_digest_task():
    last_day = timezone.now() - datetime.timedelta(hours=24)

    for user in User.objects.all():
        new_ads = Ad.objects.filter(date_add__gte=last_day)

        if new_ads.exists():
            html_content = render_to_string(
                'emails/daily_digest.html',
                {
                    'user': user,
                    'new_ads': new_ads,
                }
            )

            msg = EmailMultiAlternatives(
                subject='Новые объявления!',
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[user.email],
            )
            msg.attach_alternative(html_content, "text/html")
            msg.send()