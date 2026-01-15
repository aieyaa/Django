from django.contrib import admin

from . import models

class ArticleAdmin (admin.ModelAdmin):
    list_display = ['title', 'status', 'published', 'user']
    search_fields = ['title', 'content']
    list_filter = ['status', 'published', 'category', 'tags']
    list_per_page = 25
    list_editable = ['status',]

# Register your models here.
admin.site.register(models.Article, ArticleAdmin)
admin.site.register(models.Category)
admin.site.register(models.Tag)