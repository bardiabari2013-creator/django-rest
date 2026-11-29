from django.contrib import admin
from .models import Catergory, MenuItem

@admin.register(Catergory)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id','name']
    search_fields = ['names']


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ['id','name','category','price','is_avalible']
    list_filter = ['category','is_avalible']
    search_fields = ['name','description']
    list_editable = ['price','is_avalible']