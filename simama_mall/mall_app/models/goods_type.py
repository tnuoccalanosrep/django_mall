from django.db import models
from . import base

class GoodsType(models.Model, base.BaseModel):
    code = models.CharField(max_length=50, verbose_name='商品类型编码')
    name = models.CharField(max_length=100, verbose_name='商品类型')
    enable = models.BooleanField(verbose_name='启用/禁用', default=True)
    class Meta:
        app_label = 'mall_app'
        db_table = 'goods_type'
    def __str__(self):
        return self.name