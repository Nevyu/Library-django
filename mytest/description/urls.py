from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static
from main.views import book_detail
from description.views import search_books
urlpatterns = [
    path('',views.de_home,name='de_home'),
    path('BlogAdd',views.add_blog,name='add_blog'),
    path('delete/<int:blog_id>/', views.delete_blog, name='delete_blog'),
    path('profile/<str:username>/', views.user_profile, name='user_profile'),
    path('book/<int:book_id>/', book_detail, name='book_detail'),
    path('search/<str:username>/', search_books, name='search_books'),  # Поиск книг
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
