from email.policy import default
from django.db import models
from users.models import User
from datetime import date

class description(models.Model):  # Название модели лучше с заглавной буквы
    title = models.CharField('Title', max_length=50)
    genre = models.CharField('Genre', max_length=100)
    text = models.TextField('About')
    date = models.DateField(default=date(2006, 8, 21))
    image=models.ImageField(upload_to='blog_image',default='main/static/img/books/2497.jpeg')
    user = models.ForeignKey(
        to=User,
        on_delete=models.CASCADE,
        null=True, blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)  # Дата создания

    def __str__(self):
        return self.title
