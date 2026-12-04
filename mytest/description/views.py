from django.shortcuts import render,redirect,get_object_or_404
from .models import  description
from .forms import descriptionForms
from users.models import User
from main.models import Basket
from django.shortcuts import HttpResponseRedirect
from users.forms import UserLoginForm, UserRegistrationForm,UserProfileForm

# Create your views here.
def is_moderator(user):
    return user.is_superuser or getattr(user, 'is_moderator', False)
def de_home(request):
    user_image = request.user.image if request.user.is_authenticated else None

    # Получаем блоги и сортируем по убыванию `created_at`
    de = description.objects.all().order_by('-created_at')
    users = User.objects.all()
    context = {
        'des_': de,
        'user_img': user_image,
        'users': users,

    }
    return render(request, 'description/de_home.html', context)
def add_blog(request):
    error = ''
    if request.method == 'POST':
        form = descriptionForms(request.POST, request.FILES)  # <-- Добавь request.FILES
        if form.is_valid():
            new_blog = form.save(commit=False)
            new_blog.user = request.user
            new_blog.save()
            return redirect('de_home')
        else:
            error = 'Enter true values'

    form = descriptionForms()
    data = {
        'form': form,
        'error': error
    }
    return render(request, 'description/add_blog.html', data)

def delete_blog(request, blog_id):
    blog = get_object_or_404(description, id=blog_id)
    user = request.user
    allowed = user.is_authenticated and (
        user.is_superuser or getattr(user, 's_moderator', False) or blog.user_id == user.id
    )
    if request.method != 'POST' or not allowed:
        return redirect('de_home')
    blog.delete()
    return redirect('de_home')


def user_profile(request, username):
    user_obj = get_object_or_404(User, username=username)  # Получаем пользователя по username

    if request.method == 'POST' and request.user == user_obj:  # Разрешаем редактировать только владельцу профиля
        form = UserProfileForm(instance=user_obj, data=request.POST, files=request.FILES)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect(f'/profile/{user_obj.username}/')
    else:
        form = UserProfileForm(instance=user_obj)

    # Получаем корзину пользователя, чью страницу открыли
    basket_items = Basket.objects.filter(user=user_obj)
    count = basket_items.count()

    # Получаем блоги пользователя, чью страницу открыли
    de = description.objects.filter(user=user_obj).order_by('-created_at')

    context = {
        'form': form,
        'data': basket_items,
        'count': count,
        'des': de,
        'user_obj': user_obj,  # Передаем объект владельца страницы
        'is_owner': request.user == user_obj,  # Флаг: текущий пользователь = владелец страницы?
    }
    return render(request, 'description/friendprofile.html', context)

def search_books(request,username):
    user_obj = get_object_or_404(User, username=username)  # Получаем пользователя по username
    query = request.GET.get('query', '')  # Получаем поисковый запрос
    me=1
    if query:
        results = Basket.objects.filter(user=user_obj, product__title__icontains=query)  # Фильтруем по названию
    else:
        results = Basket.objects.filter(user=user_obj)  # Показываем все книги

    return render(request, 'main/basket.html', {'data': results, 'query': query,'me':me})