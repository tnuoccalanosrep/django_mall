from django.contrib import admin
from mall_app.models.banner import Banner

class BannerAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'link', 'img', 'create_time', 'enabled')
    search_fields = ('name',)
    ordering = ('create_time',)


admin.site.register(Banner, BannerAdmin)