from django.contrib import admin
from mall_app.models.address import Address


@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_filter = ('user', 'mobile', 'create_time')
    list_display = ('user', 'receiver_name', 'mobile', 
    'province', 'city', 'district', 'detail', 'is_default', 'create_time')
