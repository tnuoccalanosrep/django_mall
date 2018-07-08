from django.contrib import admin
from mall_app.models.goods import Goods
from mall_app.models.goods_spec import GoodsSpec
from django.utils.html import format_html
from mall_app.utils.image_helper import ImageHelper
import time

class SpecsInline(admin.TabularInline):
    model = GoodsSpec
    extra = 1

@admin.register(Goods)
class GoodsAdmin(admin.ModelAdmin):
    list_filter = ('id', 'name', 'summary')
    list_display = ('name', 'code', 'img', 'price', 'enabled')
    fields = ('goods_type', 'code', 'name', 'summary', 'img', 'show_thumb', 'show_imgs',
              'show_thumbs', 'content', 'origin_price', 'price', 'enabled', 'is_recommend')
    readonly_fields = ('show_thumb', 'show_thumbs', 'show_imgs')
    inlines = [SpecsInline]

    def show_thumb(self, obj):
        thumb = obj.img.name
        return format_html('<img src="%s?imageslim"  width="200px"/>'% thumb)
    show_thumb.short_description = '缩略图'

    def show_imgs(self, obj):
        return format_html('<input type="file" multiple="multiple" name="imgs" />')
    show_imgs.short_description = '商品多方位展示图'

    def show_thumbs(self, obj):
        thumbs = obj.imgs
        ret = ''
        if thumbs != None:
            imgs = thumbs.split(',')
            for i in imgs:
                ret += '<img src="%s?imageslim" width="200px" />'% i
        return format_html(ret)
    show_thumbs.short_description = '对应缩略图'

    def save_model(self, request, obj, form, change):
        uploader = ImageHelper()
        imgs = request.FILES.getlist('imgs')
        imgs_url = ''
        i = 1
        for img in imgs:
            key = "{}_{}.jpg".format(time.strftime(r'%Y%m%d%H%M%S', time.localtime()), str(i))
            imgs_url += uploader.upload_file(img, key)
            if i < len(imgs):
                imgs_url += ','
            i += 1
        if imgs_url != '':
            obj.imgs = imgs_url
        return super(GoodsAdmin, self).save_model(request, obj, form, change)
