from django.db import models
from django.contrib.auth.models import User
from django_ckeditor_5.fields import CKEditor5Field
from django.urls import reverse


class Category(models.Model):
    name = models.CharField(max_length=64, unique=True, verbose_name='Название')

    def __str__(self):
        return self.name


class Ad(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='ad',
                               verbose_name='Автор объявления')
    title = models.CharField(max_length=64, verbose_name='Название')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='ad',
                                 verbose_name='Категория')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    content = CKEditor5Field(verbose_name='Содержание объявления')

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('ad', kwargs={'pk': self.pk})


class Response(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='response',
                             verbose_name='Пользователь')
    ad = models.ForeignKey(Ad, on_delete=models.CASCADE, related_name='response',
                           verbose_name='Объявление')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    text = models.TextField(verbose_name='Содержание')

    STATUS_CHOICES = [
        ('pending', 'Ожидает проверки'),
        ('accepted', 'Принят'),
        ('rejected', 'Отклонен'),
    ]
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending',
                              verbose_name="Статус отклика")

    def __str__(self):
        return f'Отклик от {self.user}: {self.text}'
