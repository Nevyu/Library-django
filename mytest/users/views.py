from django.utils.http import url_has_allowed_host_and_scheme
from django.shortcuts import render, HttpResponseRedirect
from django.urls import reverse
from django.contrib import auth
from users.models import User
from users.forms import UserLoginForm, UserRegistrationForm,UserProfileForm
from main.models import Basket
from django.shortcuts import get_object_or_404
from main.models import Basket
from django.shortcuts import redirect
from main.models import BooksMain, OwnBooks
from main.views import basket_view,basket_remove
def login(request):
    if request.method == 'POST':
        form = UserLoginForm(data=request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = auth.authenticate(username=username, password=password)
            if user:
                auth.login(request, user)
                next_url = request.POST.get('next') or request.GET.get('next')
                if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
                    return HttpResponseRedirect(next_url)
                return HttpResponseRedirect('/')
            else:
                form.add_error(None, 'Неправильный логин или пароль')
    else:
        form = UserLoginForm()

    context = {'form': form}
    return render(request, 'users/login.html', context)

def registration(request):
    if request.method == 'POST':
        form = UserRegistrationForm(data=request.POST)
        if form.is_valid():
            new_user = form.save()
            # Сразу входим, чтобы не заставлять вводить пароль второй раз
            auth.login(request, new_user, backend='django.contrib.auth.backends.ModelBackend')
            return HttpResponseRedirect('/')
        else:
            print(form.errors)  # Для отладки
    else:
        form = UserRegistrationForm()

    context = {'form': form}
    return render(request, 'users/registration.html', context)


from django.contrib.auth.decorators import login_required

def basket_remove(request, basket_id):
    if not request.user.is_authenticated:
        return redirect('login')
    basket_item = get_object_or_404(Basket, id=basket_id, user=request.user)
    basket_item.delete()
    return redirect('basket')


from description.models import  description
@login_required
def profile(request):
    user = request.user
    if request.method == 'POST':
        form = UserProfileForm(instance=request.user, data=request.POST, files=request.FILES)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect('/lol/profile')
        else:
            print(form.errors)
    else:
        form = UserProfileForm(instance=request.user)

    # Корзина для текущего пользователя
    basket_items = Basket.objects.filter(user=request.user)
    count = basket_items.count()  # Количество книг
    de = description.objects.filter(user=request.user).order_by('-created_at')
    context = {
        'form': form,
        'data': basket_items,  # Передаем книги из корзины
        'count': count,  # Добавляем количество книг
        'user': user,
        'range': range(10),
        'des':de,
    }
    return render(request, 'users/profile.html', context)



