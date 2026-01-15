from django.db import models
from django.utils import timezone

from django.contrib.auth import get_user_model
User = get_user_model()

class Category(models.Model):
    title = models.CharField(max_length=255)

    def __str__(self):
        return self.title
    class Meta:
        verbose_name = "Catégorie"
        verbose_name_plural = "Catégories"



class Tag(models.Model):
    word = models.CharField(max_length=50)

    def __str__(self):
        return self.word
    class Meta:
        verbose_name = "Tag"
        verbose_name_plural = "Tags"


# Create your models here.
class Article(models.Model):
    class Status(models.TextChoices):
        DRAFT = "draft", "Brouillon"
        PUBLISHED = "published", "Publié"
        CLOSED = "CL", "Fermé"

    status = models.CharField( max_length=10, choices=Status.choices, default=Status.DRAFT)
    title = models.CharField(max_length=255)
    content = models.TextField("Contenu", blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    modified_at = models.DateTimeField(auto_now=True)
    published = models.DateTimeField(
        verbose_name="Date de publication",
        default=timezone.now, blank=True )

    category = models.ForeignKey(
        'Category', on_delete=models.CASCADE, null=True)
    tags = models.ManyToManyField('Tag', blank=True)

    thumb = models.ImageField(upload_to='images/%Y/%m', blank=True)
    cover = models.ImageField(upload_to='images/%Y/%m', blank=True)
    
# titre de l'élement qu'on est en train de créer
    def __str__(self) -> str:
        return super().__str__()

# servir pour l'admin
    class Meta:
        verbose_name = "Article"
        verbose_name_plural = "Articles"