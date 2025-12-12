from django.db import models
from django.utils import timezone
# Create your models here.
class Post(models.Model):
    class Status(models.TextChoices):
        DRAFT = 'DF', 'Draft'
        PUBLISHED = 'PB', 'Published'
    title = models.CharField(max_length=250)
    slug = models.SlugField(max_length=250)
    author = models.ForeignKey('auth.User', on_delete=models.CASCADE, related_name='blog_posts') #relacion con el modelo User
    body = models.TextField()
    publish = models.DateTimeField(default=timezone.now) #fecha de publicacion
    created = models.DateTimeField(auto_now_add=True) #fecha de creacion
    updated = models.DateTimeField(auto_now=True) #fecha de actualizacion
    status = models.CharField(max_length=2, choices=Status.choices, default=Status.DRAFT) #estado del post

    class Meta: #clase interna para metadatos del modelo
        ordering = ('-publish',) #ordenar por fecha de publicacion descendente
        indexes = [
            models.Index(fields=['-publish']), #indice para optimizar consultas por fecha de publicacion
        ]

    def __str__(self):
        return self.title