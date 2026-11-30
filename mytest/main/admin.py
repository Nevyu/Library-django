from django.contrib import admin

from .forms import ForAdminForm
from .models import BooksMain, OwnBooks, Basket, Message, ForAdmin, AuthorsMain, Review, ChatGroup, GroupMessage, Rating

# Register your models here.
admin.site.register(BooksMain)
admin.site.register(OwnBooks)
admin.site.register(Basket)
admin.site.register(Message)
admin.site.register(ForAdmin)
admin.site.register(AuthorsMain)
admin.site.register(Review)
admin.site.register(ChatGroup)
admin.site.register(GroupMessage)
admin.site.register(Rating)