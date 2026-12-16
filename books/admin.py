from django.contrib import admin
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):

    list_display = ('id', 'name', 'author', 'publisher', 'year')

    search_fields = ('name', 'author', 'publisher')

    list_filter = ('year',)