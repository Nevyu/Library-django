from django.shortcuts import render
from django.http import HttpResponse
import os
from django.conf import settings
from django.core.paginator import Paginator
from django.shortcuts import  HttpResponseRedirect
from unicodedata import category
from users.forms import UserLoginForm, UserRegistrationForm,UserProfileForm
from django.contrib.auth import logout
from django.shortcuts import redirect
from main.models import BooksMain, OwnBooks
from django.db.models import Avg
from users.models import User
from main.forms import AddBooksForm
from main.models import Basket
from django.contrib.auth.decorators import login_required

from .forms import AddAuthorsForm, ReviewForm
from .models import Message, AuthorsMain, Review
from .models import ForAdmin
from django.http import HttpResponseBadRequest
from main.forms import ForAdminForm
from django.shortcuts import get_object_or_404
# Create your views here.
from django.shortcuts import render
from django.http import HttpResponseBadRequest
from .models import *
from .models import ChatGroup
from .forms import ChatCreateForm
from .forms import RatingForm
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

def index(request):
    chat_group=get_object_or_404(ChatGroup,group_name='public-chat')
    chat_messages=chat_group.chat_messages.all()[:30]
    # Новости и топ-книга (админская часть)
    top_admin_entry = ForAdmin.objects.exclude(top_book__isnull=True).exclude(top_book="").order_by('-id').first()
    latest_top_book = top_admin_entry.top_book if top_admin_entry else None
    news = ForAdmin.objects.order_by('-id')

    form=ChatCreateForm()
    if request.htmx:
        form=ChatCreateForm(request.POST)
        if form.is_valid:
            message=form.save(commit=False)
            message.author=request.user
            message.group=chat_group
            message.save()
            context={
                'message':message,
                'user':request.user,
            }
            return render(request,'main/partials/chat_messages_p.html',context)

    # Рендерим основную страницу
    return render(request, 'main/web.html', {
        'chat_messages':chat_messages,
        'form':form,
        'latest_top_book': latest_top_book,     # топ-книга
        'news': news                            # список новостей
    })

def plan(request):
    return HttpResponse("<h1>World</h1>")

def read(request):
    return HttpResponse("<p>Read</p>")


def new_book_ids(limit=5):
    """id последних добавленных книг — для стикера NEW! в каталоге."""
    return set(BooksMain.objects.order_by('-date').values_list('id', flat=True)[:limit])


def catalog(request):
    books_list = BooksMain.objects.all()
    paginator = Paginator(books_list, 12)  # 10 книг на странице
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    last_books = BooksMain.objects.order_by('-date')[:5]
    authors = AuthorsMain.objects.order_by('-id')
    reviews = {book.id: book.reviews.all().order_by('-created_at') for book in books_list}
    context = {
        'page_obj': page_obj,
        'books': page_obj,  # Добавляем книги для отображения в шаблоне
        'last_books': last_books,
        'authors':authors,
        'reviews': reviews,
        'new_ids': new_book_ids(),
    }
    return render(request, 'main/catalog.html', context)

def custom_logout(request):
    logout(request)  # Завершаем сеанс пользователя
    return redirect('login')  # Перенаправляем на страницу входа


def basket_remove(request, basket_id):
    if not request.user.is_authenticated:
        return redirect('login')
    basket_item = get_object_or_404(Basket, id=basket_id, user=request.user)
    basket_item.delete()
    return redirect('basket')


@login_required  # Требуется авторизация (LOGIN_URL из settings)
def add_book(request):
    error = ''
    if request.method == 'POST':
        form = AddBooksForm(request.POST, request.FILES)
        if form.is_valid():
            new_book = form.save(commit=False)
            new_book.user = request.user  # Присваиваем текущего пользователя
            new_book.save()  # Сохраняем объект
            return redirect('catalog_img')
        else:
            error = 'Проверьте поля формы: обложка, название, жанр и число страниц обязательны'
    else:
        form = AddBooksForm()
    data = {
        'form': form,
        'error': error,
    }
    return render(request, 'main/add_book.html', data)


@login_required  # Требуется авторизация (LOGIN_URL из settings)
def add_author(request):
    error = ''
    if request.method == 'POST':
        form = AddAuthorsForm(request.POST, request.FILES)
        if form.is_valid():
            new_book = form.save(commit=False)
            new_book.user = request.user  # Присваиваем текущего пользователя
            new_book.save()  # Сохраняем объект
            return redirect('catalog_img')
        else:
            error = 'Проверьте поля формы и попробуйте ещё раз'
    else:
        form = AddAuthorsForm()
    data = {
        'form': form,
        'error': error,
    }
    return render(request, 'main/add_author.html', data)

@login_required  # Требуется авторизация (LOGIN_URL из settings)
def basket_view(request):
    # Получаем все товары в корзине для текущего пользователя
    basket_items = Basket.objects.filter(user=request.user)
    count = basket_items.count()
    return render(request, 'main/basket.html', {'data': basket_items, 'count': count})

@login_required  # Требуется авторизация (LOGIN_URL из settings)
def basket_add(request, book_id):
    book = get_object_or_404(BooksMain, id=book_id)

    if not Basket.objects.filter(user=request.user, product=book).exists():
        Basket.objects.create(user=request.user, product=book)

    return redirect(request.META.get('HTTP_REFERER') or 'basket')


def can_manage_book(user, book):
    return user.is_authenticated and (
        user.is_superuser or getattr(user, 's_moderator', False) or book.user_id == user.id
    )


@login_required
def delete_book(request,book_id):
    book = get_object_or_404(BooksMain, id=book_id)
    # Удаляем только POST-запросом и только с правами, иначе книгу можно стереть простой ссылкой
    if request.method != 'POST' or not can_manage_book(request.user, book):
        return redirect('book_detail', book_id=book.id)
    book.delete()
    return redirect('catalog_img')

@login_required  # Требуется авторизация (LOGIN_URL из settings)
def add_news(request):
    error = ''
    if request.method == 'POST':
        news = ForAdminForm(request.POST, request.FILES)
        if news.is_valid():
            add_newss = news.save(commit=False)
            add_newss.user = request.user  # Присваиваем текущего пользователя
            add_newss.save()  # Сохраняем объект
            return redirect('home')
        else:
            error = 'Проверьте поля формы и попробуйте ещё раз'
    else:
        news = ForAdminForm()
    data = {
        'news': news,
        'error': error,
    }
    return render(request, 'main/addnews.html', data)

def reload_books(request):
    books = BooksMain.objects.all()
    paginator = Paginator(books, 12)  # 10 книг на страницу
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'main/books_partial.html', {'books': page_obj, 'page_obj': page_obj, 'new_ids': new_book_ids()})


def book_detail(request, book_id):
    book = get_object_or_404(BooksMain, id=book_id)
    reviews = book.reviews.all()
    error = ''

    reviews_with_ratings = []

    for review in reviews:
        try:
            rating = Rating.objects.get(user=review.user, book=book)
            user_rating = rating.rating
        except Rating.DoesNotExist:
            user_rating = None  # Если не поставил рейтинг
        reviews_with_ratings.append({
            'review': review,
            'rating': user_rating
        })

    user_rating = None
    if request.user.is_authenticated:
        rating_obj = Rating.objects.filter(user=request.user, book=book).first()
        if rating_obj:
            user_rating = rating_obj.rating

    if request.method == 'POST' and not request.user.is_authenticated:
        return redirect('login')

    if request.method == 'POST':
        form = ReviewForm(request.POST, request.FILES)
        if form.is_valid():
            new_rev = form.save(commit=False)
            new_rev.user = request.user
            new_rev.book = book
            new_rev.save()
            return redirect('book_detail', book_id=book.id)
        else:
            error = 'Напишите текст отзыва и выберите категорию'
    else:
        form = ReviewForm()

    avg_rating = Rating.objects.filter(book=book).aggregate(Avg('rating'))['rating__avg']
    avg_rating = round(avg_rating or 0,2)
    sums=Rating.objects.filter(book=book).count()

    return render(request, 'main/book_detail.html', {
        'book': book,
        'reviews': reviews,
        'form': form,
        'error': error,
        'user_rating': user_rating,  # <- добавим в контекст
        'reviews_with_ratings': reviews_with_ratings,
        'avg_rating': avg_rating,
        'sums':sums,
    })




def search_books(request):
    query = request.GET.get('query', '')  # Получаем поисковый запрос
    user = request.user  # Берем текущего пользователя
    me=1
    if query:
        results = Basket.objects.filter(user=user, product__title__icontains=query)  # Фильтруем по названию
    else:
        results = Basket.objects.filter(user=user)  # Показываем все книги

    return render(request, 'main/basket.html', {'data': results, 'query': query,'me':me})



def big_catalog(request):
    books_list = BooksMain.objects.all()
    paginator = Paginator(books_list, 27)  # книг на странице
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    last_books = BooksMain.objects.order_by('-date')[:5]
    authors = AuthorsMain.objects.order_by('-id')
    reviews = {book.id: book.reviews.all().order_by('-created_at') for book in books_list}
    context = {
        'page_obj': page_obj,
        'books': page_obj,  # Добавляем книги для отображения в шаблоне
        'last_books': last_books,
        'authors':authors,
        'reviews': reviews,
        'new_ids': new_book_ids(),
    }
    return render(request, 'main/big_catalog.html', context)

def reload_bookss(request):
    page_number = request.GET.get('page')
    books_list = BooksMain.objects.all()
    paginator = Paginator(books_list, 27)
    page_obj = paginator.get_page(page_number)
    context = {
        'books': page_obj,
        'page_obj': page_obj,
        'new_ids': new_book_ids(),
    }
    return render(request, 'main/partials/book_list_partial.html', context)

@csrf_exempt
def submit_rating(request, book_id):
    if not request.user.is_authenticated:
        return JsonResponse({'success': False, 'error': 'login'}, status=401)
    if request.method == 'POST':
        try:
            user = request.user
            rating = int(request.POST.get('rating'))
            if not 1 <= rating <= 5:
                return JsonResponse({'success': False, 'error': 'rating'}, status=400)
            book = get_object_or_404(BooksMain, id=book_id)
            review_obj, created = Rating.objects.get_or_create(user=user, book=book)
            review_obj.rating = rating
            review_obj.save()

            ratings = Rating.objects.filter(book=book)
            avg = round(ratings.aggregate(Avg('rating'))['rating__avg'] or 0, 2)
            return JsonResponse({'success': True, 'rating': rating, 'avg': avg, 'count': ratings.count()})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)}, status=500)
    return JsonResponse({'success': False, 'error': 'method'}, status=405)
