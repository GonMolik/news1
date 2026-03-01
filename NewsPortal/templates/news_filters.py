import django_filters
from .models import News
from django import forms

class NewsFilter(django_filters.FilterSet):
    title = django_filters.CharFilter(
        field_name='title',
        lookup_expr='icontains',
        label='Название'
    )
    author__username = django_filters.CharFilter(
        field_name='author__username',
        lookup_expr='icontains',
        label='Автор'
    )
    created_at__gte = django_filters.DateFilter(
        field_name='created_at',
        lookup_expr='gte',
        label='Позже даты',
        widget=forms.DateInput(attrs={'type': 'date'})
    )

    class Meta:
        model = News
        fields = []
