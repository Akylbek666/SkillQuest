from django.contrib import admin
from .models import Profile, Item, UserItem

# Register your models here.

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'xp', 'created_at')


admin.site.register(Item)
admin.site.register(UserItem)