from django.db import models
from . import base

class Banner(models.Model, base.BaseModel):
    name = models.CharField(max_length=50, verbose_name='图片名称', blank=True)
    link = models.CharField(max_length=255, verbose_name='跳转地址', blank=True)
    url = models.CharField(max_length=255, verbose_name='图片地址')
    create_time = models.DateTimeField(verbose_name='创建时间', auto_now_add=True)
    update_time = models.DateTimeField(verbose_name='更新时间', auto_now=True)
    enabled = models.BooleanField(verbose_name='启用/禁用')
    class Meta:
        app_label = 'mall_app'
        db_table = 'banner'
    def __str__(self):
        return self.name