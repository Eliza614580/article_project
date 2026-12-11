from django.shortcuts import render, redirect, get_object_or_404
from .models import Article
from .forms import ArticleForm
from rest_framework import viewsets
from .serializers import ArticleSerializer


# Список публикаций
def article_list(request):
    articles = Article.objects.all()

    return render(request, 'articles/article_list.html', {
        'articles': articles
    })


# Создание публикации
def article_create(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('article_list')
    else:
        form = ArticleForm()

    return render(request, 'articles/article_create.html', {
        'form': form
    })


# Редактирование публикации
def article_edit(request, pk):
    article = get_object_or_404(Article, pk=pk)

    if request.method == 'POST':
        form = ArticleForm(request.POST, instance=article)

        if form.is_valid():
            form.save()
            return redirect('article_list')
    else:
        form = ArticleForm(instance=article)

    return render(request, 'articles/article_edit.html', {
        'form': form,
        'article': article
    })
# REST API публикаций
class ArticleViewSet(viewsets.ModelViewSet):
    queryset = Article.objects.all()
    serializer_class = ArticleSerializer