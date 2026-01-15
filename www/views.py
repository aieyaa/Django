from django.shortcuts import render
from django.views.generic import ListView, DetailView
from django.http import HttpResponse

from .models import Article , Category

# Create your views here.
def home(request):
    return HttpResponse("Hello, World!") 

class ArticleList(ListView):
    model = Article
    template_name = 'article_list.html'
    context_object_name = 'articles'
    ordering = ['-published']

class ArticleDetail(DetailView):
    model = Article
    template_name = 'article_single.html'
    context_object_name = 'article'

def CategoryView(request, category_id):
    category = Category.objects.get(id=category_id)
    articles = Article.objects.filter(category=category).order_by('-published')
    context = {
        'title': category,
        'articles': articles
    }
    return render(request, 'category.html', context)