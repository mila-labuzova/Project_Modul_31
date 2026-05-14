from django.contrib import admin
from .models import Category, Ad, Response


class AdAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'created_at')
    list_filter = ('category',)
    search_fields = ('name',)


class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


class ResponseAdmin(admin.ModelAdmin):
    list_display = ('user', 'ad', 'created_at')
    list_filter = ('ad',)
    search_fields = ('name',)

admin.site.register(Category, CategoryAdmin)
admin.site.register(Ad, AdAdmin)
admin.site.register(Response, ResponseAdmin)


