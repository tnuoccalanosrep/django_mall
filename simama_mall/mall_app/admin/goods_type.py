from django.contrib import admin
from mall_app.models.goods_type import GoodsType

@admin.register(GoodsType)
class GoodsTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'enabled')
