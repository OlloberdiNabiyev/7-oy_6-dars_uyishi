from django.contrib import admin
from .models import Elon, Category, Author, Comment, ElonMark

admin.site.register(Elon)
admin.site.register(Category)
admin.site.register(Author)
admin.site.register(Comment)
admin.site.register(ElonMark)