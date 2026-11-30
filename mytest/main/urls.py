"""
URL configuration for mytest project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path
from . import views
from .views import custom_logout, basket_add
from django.conf import settings
from django.conf.urls.static import static
from users.views import profile
urlpatterns = [
    path('',views.index,name='home'),
    path('read',views.read,name='read'),
    path('catalog/',views.catalog,name='catalog_img'),
    path('plan',views.plan,name='plan'),
    path('logout/', custom_logout, name='logout'),
    path('AddMyBooks',views.add_book,name='add_book'),
    path('AddAuthors',views.add_author,name='add_author'),
    path('basket/add/<int:book_id>/', views.basket_add, name='basket_add'),
    path('basket/', views.basket_view, name='basket'),
    path('basket/remove/<int:basket_id>/', views.basket_remove, name='basket_remove'),
    path('delete/<int:book_id>/', views.delete_book, name='delete_book'),
    path('AddNews',views.add_news,name='add_news'),
    path('reload_books/', views.reload_books, name='reload_books'),
    path('book/<int:book_id>/', views.book_detail, name='book_detail'),
    path('search/', views.search_books, name='search_books'),  # Поиск книг
    path('chat',views.index,name='chat'),
    path('books/',views.big_catalog,name='books'),
    path('reload_bookss/', views.reload_bookss, name='reload_bookss'),
    path('submit-rating/<int:book_id>/', views.submit_rating, name='submit_rating'),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)