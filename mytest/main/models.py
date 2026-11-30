from email.policy import default
from enum import unique
from django.db import models
from users.models import User
from datetime import timedelta
class OwnBooks(models.Model):
    owner=models.CharField(max_length=128,unique=True, default=None)
    def __str__(self):
        return self.owner  # Возвращает имя владельца для удобства
# Create your models here.
class BooksMain(models.Model):
    GENRE_CHOICES = {
        'fiction': [
            ('fantasy', 'Фэнтези'),
            ('sci-fi', 'Научная фантастика'),
            ('detective', 'Детектив'),
            ('thriller', 'Триллер'),
            ('horror', 'Ужасы'),
            ('romance', 'Любовный роман'),
            ('historical', 'Исторический роман'),
            ('adventure', 'Приключения'),
            ('military', 'Военная проза'),
            ('psychological', 'Психологическая проза'),
            ('satire', 'Сатира / юмор'),
            ('magic_realism', 'Магический реализм'),
            ('realism', 'Реализм / натурализм'),
        ],
        'nonfiction': [
            ('biography', 'Биографии'),
            ('memoir', 'Мемуары'),
            ('history', 'История'),
            ('psychology', 'Психология'),
            ('philosophy', 'Философия'),
            ('science', 'Наука'),
            ('self_help', 'Саморазвитие'),
            ('economics', 'Экономика / бизнес'),
            ('politics', 'Политология'),
            ('sociology', 'Социология'),
            ('journalism', 'Журналистика'),
            ('religion', 'Религия'),
            ('travel', 'Путешествия'),
            ('art', 'Искусство'),
            ('cooking', 'Кулинария'),
            ('health', 'Здоровье'),
            ('education', 'Образование'),
        ]
    }
    CATEGORY_CHOICES = [
        ('fiction', 'Художественная литература'),
        ('nonfiction', 'Научно-популярная литература'),
    ]
    title=models.CharField(max_length=250,unique=True, default=None)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES,default='nonfiction')
    genre = models.CharField(max_length=30)
    about=models.TextField(default=None, blank=True)
    date = models.DateTimeField(auto_now_add=True)
    image=models.ImageField(upload_to='media',default='main/static/img/books/2497.jpeg')
    pages = models.PositiveIntegerField(default=0)
    user = models.ForeignKey(
        to=User,
        on_delete=models.CASCADE,
        related_name='books',  # Удобное обратное отношение
        null=True, blank=True
    )
    def __str__(self):
        return self.title  # Возвращает название книги для удобства

class Basket(models.Model):
    user=models.ForeignKey(to=User,on_delete=models.CASCADE)
    product=models.ForeignKey(to=BooksMain,on_delete=models.CASCADE)
    created_timestamp=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f'корзина для {self.user.username} | продукт: {self.product.title}'

class ChatGroup(models.Model):
    group_name=models.CharField(max_length=128,unique=True)

    def __str__(self):
        return self.group_name

class GroupMessage(models.Model):
    group=models.ForeignKey(ChatGroup,related_name='chat_messages',on_delete=models.CASCADE)
    author=models.ForeignKey(User,on_delete=models.CASCADE)
    body=models.CharField(max_length=300)
    created=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.author.username}:{self.body}'

    class Meta:
        ordering=['-created']

class Message(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='messages')
    text = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username}: {self.text[:20]}"

class ForAdmin(models.Model):
    user=models.ForeignKey(to=User,on_delete=models.CASCADE)
    news = models.TextField()
    top_book = models.CharField(max_length=255, null=True, blank=True)
    def __str__(self):
        return self.news

class AuthorsMain(models.Model):
    name=models.CharField(max_length=250,unique=True, default=None)
    genre=models.CharField(max_length=250, default=None, blank=True)
    about=models.TextField(default=None, blank=True)
    bdate = models.DateField(null=True, blank=True)
    ddate = models.DateField(null=True, blank=True)
    image=models.ImageField(upload_to='media',default='main/static/img/books/2497.jpeg')
    user = models.ForeignKey(
        to=User,
        on_delete=models.CASCADE,
        related_name='authors',  # Удобное обратное отношение
        null=True, blank=True
    )
    def __str__(self):
        return self.name  # Возвращает название книги для удобства


class Review(models.Model):
    CATEGORY_CHOICES = [
        ('idea', 'Моя идея'),
        ('author', 'Об авторе'),
        ('content', 'О содержании'),
        ('other', 'Другое'),
    ]

    book = models.ForeignKey(BooksMain, on_delete=models.CASCADE, related_name="reviews")
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    image = models.ImageField(upload_to='review_images/', null=True, blank=True)  # Поле для фото
    created_at = models.DateTimeField(auto_now_add=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='other')  # Ключевое слово
    rating = models.OneToOneField('Rating', on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"Review by {self.user.username} on {self.book.title}"

class Rating(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(BooksMain, on_delete=models.CASCADE)
    rating = models.PositiveIntegerField(default=0)

    class Meta:
        unique_together = ('user', 'book')