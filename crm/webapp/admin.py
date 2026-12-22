from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User

from .models import Categories, Info


@admin.action(description='Approve selected accounts')
def approve_accounts(modeladmin, request, queryset):
    count = queryset.update(is_active=True)
    modeladmin.message_user(request, f'{count} account(s) approved.')


admin.site.unregister(User)


@admin.register(User)
class AccountAdmin(UserAdmin):
    list_display = ['username', 'email', 'is_active', 'is_staff', 'date_joined']
    actions = [approve_accounts]


@admin.register(Info)
class InfoAdmin(admin.ModelAdmin):
    list_display = ['fName', 'lName', 'price', 'tall', 'weight']
    filter_horizontal = ('categories',)


@admin.register(Categories)
class CategoriesAdmin(admin.ModelAdmin):
    list_display = ['name', 'date']
