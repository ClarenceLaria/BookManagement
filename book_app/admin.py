from enum import verify

from django.contrib import admin
from .models import Book, Author, Publisher, Category


def approval(modelAdmin, Request, queryset):
    queryset.update(verified = True)
approval.short_description = "approved"
# Register your models here.

class BookAdmin (admin.ModelAdmin):
    model = Book
    list_display = ('title', 'published_date', 'year')
    list_filter = ('title', 'isbn')
    search_fields = ('title',)
    fieldsets = (('book information',{ 'fields':('title','isbn')}),('others', {'fields': ('published_date',)}),)
    readonly_fields = ('title',)
    def year(self, obj):
        return obj.published_date.year
    year.short_description = 'year'
    actions = [approval]
admin.site.register(Book,BookAdmin)
admin.site.register(Author)
admin.site.register(Publisher)
admin.site.register(Category)
admin.site.site_header='Book Management'
admin.site.site_title='Admin Pannel'
admin.site.index_title='Dashboard for admin'
