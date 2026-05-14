from django import forms
from .models import Ad, Response


# форма создания объявления
class CreateAdForm(forms.ModelForm):
    class Meta:
        model = Ad
        fields = [
            'title',
            'category',
            'content',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите название объявления'
            }),
            'category': forms.Select(attrs={
                'class': 'form-select'
            }),
        }


# форма создания отклика
class CreateResponseForm(forms.ModelForm):
    class Meta:
        model = Response
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Напишите ваш отклик здесь. Он появится после одобрения автора'
            }),
        }