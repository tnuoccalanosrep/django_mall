import os

from django.db import models
from simama_mall.settings import MEDIA_ROOT
# from mall_app.utils.image_helper import ImageHelper
from mall_app.utils.qiniu_storage import QiniuStorage
from . import base
import time

class Banner(models.Model, base.BaseModel):
    name = models.CharField(max_length=50, verbose_name='图片名称', blank=True)
    link = models.CharField(max_length=255, verbose_name='跳转地址', blank=True)
    img = models.ImageField(max_length=255, verbose_name='图片地址', storage=QiniuStorage())
    create_time = models.DateTimeField(verbose_name='创建时间', auto_now_add=True)
    update_time = models.DateTimeField(verbose_name='更新时间', auto_now=True)
    enabled = models.BooleanField(verbose_name='启用/禁用', default=True)
    class Meta:
        verbose_name = 'Banner'
        verbose_name_plural = 'Banner管理'
        app_label = 'mall_app'
        db_table = 'banner'
    def __str__(self):
        return self.name

