from django.contrib import admin
from mall_app.models.order import Order

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_filter = ('order_no', 'status')
