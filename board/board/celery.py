import os
from celery import Celery
from celery.schedules import crontab

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'board.settings')

app = Celery('board')
app.config_from_object('django.conf:settings', namespace='CELERY')

app.autodiscover_tasks()


app.conf.beat_schedule = {
    'daily_digest_6pm': {
        'task': 'classifieds.tasks.daily_digest_task',
        'schedule': crontab(hour=18, minute=00),
    },
}
