from django.contrib import admin
from mall_app.models.goods import Goods
from django.utils.html import format_html

@admin.register(Goods)
class GoodsAdmin(admin.ModelAdmin):
    list_filter = ('id', 'name', 'summary')
    fields = ('goods_type', 'code', 'name', 'summary', ('img', 'show_thumb'), 'show_imgs', 'show_thumbs', 'content', 'origin_price', 'price', 'enable', 'is_recommend')
    readonly_fields = ('show_thumb', 'show_thumbs', 'show_imgs')
    
    def show_thumb(self, obj):
        thumb = obj.thumb.name
        return format_html('<img ref="%s" />'% thumb)
    show_thumb.short_description = '缩略图'
    
    def show_imgs(self, obj):
        return format_html('<input type="file" multiple="multiple" name="imgs" />')
    show_imgs.short_description = '商品多方面展示图'

    def show_thumbs(self, obj):
        thumbs = obj.thumbs
        ret = ''
        if thumbs != None :
            for i in thumbs.split(','):
                ret += '<img ref="%s" />'% i
        return format_html(ret)
    show_thumbs.short_description = '缩略图展示'
    
    