from django.contrib import admin
from mall_app.models.user import User

@admin.register(User)
class OrderAdmin(admin.ModelAdmin):
    list_filter = ('id', 'name', 'nickname')