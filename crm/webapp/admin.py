from django.contrib import admin

from .models import *

from django.contrib import admin
from .models import Info, Categories

@admin.register(Info)
class InfoAdmin(admin.ModelAdmin):
    list_display = ['fName', 'lName', 'price', 'tall', 'weight']
    filter_horizontal = ('categories',)  
@admin.register(Categories)
class CategoriesAdmin(admin.ModelAdmin):
    list_display = ['name', 'date']
 