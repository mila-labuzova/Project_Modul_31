import django_filters
from django_filters import FilterSet
from .models import Ad, Category, Response


# фильтрация всех объявлений по категориям
class AdFilter(FilterSet):
    category = django_filters.ModelChoiceFilter(queryset=Category.objects.all(),
                                              empty_label='Все категории')

    class Meta:
       model = Ad
       fields = ['category']


# фильтрация всех откликов по объявлениям автора
class ResponseFilter(FilterSet):
    ad = django_filters.ModelChoiceFilter(queryset=Ad.objects.none(),
                                          empty_label='Все объявления')

    class Meta:
       model = Response
       fields = ['ad']

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)

        if user:
            self.filters['ad'].queryset = Ad.objects.filter(author=user)