from django.urls import path
from django.conf.urls.static import static
from www.views import ArticleList , ArticleDetail, CategoryView

urlpatterns = [
    path('',ArticleList.as_view(), name='article-list'),
    path ('article/<int:pk>/', ArticleDetail.as_view(), name='article-detail'),
    path ('category/<int:category_id>/', CategoryView, name='category-view'),
]