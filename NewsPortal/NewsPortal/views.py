from django.shortcuts import render
from .filters import NewsFilter

def news_search(request):
    filter = NewsFilter(request.GET, queryset=News.objects.all())
    return render(request, 'news/search.html', {'filter': filter})

from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView, DeleteView
from .models import News
from .forms import NewsForm

class NewsCreate(CreateView):
    form_class = NewsForm
    model = News
    template_name = 'news/edit.html'
    success_url = reverse_lazy('news_list')

    def form_valid(self, form):
        news = form.save(commit=False)
        news.type = 'news'  # устанавливаем тип автоматически
        return super().form_valid(form)

class ArticleCreate(CreateView):
    form_class = NewsForm
    model = News
    template_name = 'articles/edit.html'
    success_url = reverse_lazy('news_list')

    def form_valid(self, form):
        article = form.save(commit=False)
        article.type = 'article'  # устанавливаем тип автоматически
        return super().form_valid(form)

class NewsEdit(UpdateView):
    model = News
    form_class = NewsForm
    template_name = 'news/edit.html'
    success_url = reverse_lazy('news_list')

class NewsDelete(DeleteView):
    model = News
    success_url = reverse_lazy('news_list')
    template_name = 'news/confirm_delete.html'
