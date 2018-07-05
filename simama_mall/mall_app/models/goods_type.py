from django.db import models
from . import base
from mall_app.utils.qiniu_storage import QiniuStorage

class GoodsType(models.Model, base.BaseModel):
    code = models.CharField(max_length=50, verbose_name='商品类型编码')
    icon = models.ImageField(max_length=200, verbose_name='分类的icon', 
                             storage=QiniuStorage(), null=True, blank=True)
    parent = models.ForeignKey('self', verbose_name='父类商品', default=-1, on_delete=models.SET_NULL,
                               null=True, blank=True)
    name = models.CharField(max_length=100, verbose_name='商品类型')
    enabled = models.BooleanField(verbose_name='启用/禁用', default=True)

    class Meta:
        verbose_name = '商品分类'
        verbose_name_plural = '商品分类'
        app_label = 'mall_app'
        db_table = 'goods_type'

    def __str__(self):
        return self.name