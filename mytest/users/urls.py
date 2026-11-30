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
from django.conf import settings
from django.conf.urls.static import static
from main.views import book_detail,basket_view
from main.views import book_detail,search_books

urlpatterns = [
    path('login/',views.login,name='login'),
    path('registration/',views.registration,name='registration'),
    path('profile/',views.profile,name='profile'),
    path('basket/', basket_view, name='basket'),
    path('basket/remove/<int:basket_id>/', views.basket_remove, name='basket_remove'),
    path('book/<int:book_id>/', book_detail, name='book_detail'),
    path('book/<int:book_id>/', book_detail, name='book_detail'),
    path('search/', search_books, name='search_books'),  # Поиск книг
    path('basket/remove/<int:basket_id>/', views.basket_remove, name='basket_remove'),

]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)