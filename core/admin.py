from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Mess, MenuItem, TodayMenu, Review, UserPreference

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ['username', 'email', 'role', 'is_staff']
    list_filter = ['role', 'is_staff']
    fieldsets = UserAdmin.fieldsets + (
        ('Role Info', {'fields': ('role', 'phone_number')}),
    )

@admin.register(Mess)
class MessAdmin(admin.ModelAdmin):
    list_display = ['name', 'location', 'is_open_now', 'owner']
    list_filter = ['is_active', 'is_open_now']
    search_fields = ['name', 'location']

@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ['name', 'mess', 'price', 'diet_type', 'meal_type']
    list_filter = ['diet_type', 'meal_type', 'mess']

@admin.register(TodayMenu)
class TodayMenuAdmin(admin.ModelAdmin):
    list_display = ['mess', 'meal_type', 'date', 'is_currently_serving']
    list_filter = ['date', 'meal_type']

admin.site.register(Review)
admin.site.register(UserPreference)
