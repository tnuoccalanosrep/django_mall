from django.contrib import admin
from mall_app.models.goods_spec import GoodsSpec

@admin.register(GoodsSpec)
class GoodsSpecAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'price', 'enabled')