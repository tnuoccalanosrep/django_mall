from django.contrib import admin
from mall_app.models.banner import Banner

@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'link', 'create_time', 'enabled')
    search_fields = ('name',)
    ordering = ('-create_time',)