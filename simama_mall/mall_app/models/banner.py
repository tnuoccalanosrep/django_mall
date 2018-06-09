import os

from django.db import models
from simama_mall.settings import MEDIA_ROOT
from simama_mall.settings import IMAGE_PREFIX
from mall_app.utils.image_helper import ImageHelper
from . import base

class Banner(models.Model, base.BaseModel):
    name = models.CharField(max_length=50, verbose_name='图片名称', blank=True)
    link = models.CharField(max_length=255, verbose_name='跳转地址', blank=True)
    img = models.ImageField(max_length=255, verbose_name='图片地址')
    create_time = models.DateTimeField(verbose_name='创建时间', auto_now_add=True)
    update_time = models.DateTimeField(verbose_name='更新时间', auto_now=True)
    enabled = models.BooleanField(verbose_name='启用/禁用', default=True)
    class Meta:
        app_label = 'mall_app'
        db_table = 'banner'
    def __str__(self):
        return self.name
    def save(self):
        super(Banner, self).save()
        img_helper = ImageHelper()
        file_name = os.path.join(MEDIA_ROOT, self.img.name)
        if os.path.exists(file_name):
            ret = img_helper.upload(file_name, self.img.name)
            if ret != None and 'key' in ret:
                self.img.name = IMAGE_PREFIX + ret['key']
        super(Banner, self).save()

