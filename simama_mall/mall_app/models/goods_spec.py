from django.db import models
from .goods import Goods

class GoodsSpec(models.Model):
    goods = models.ForeignKey(Goods, verbose_name='商品', on_delete=models.CASCADE,
                              related_name='specs', related_query_name='spec')
    name = models.CharField(verbose_name='规格名称', max_length=200)
    price = models.DecimalField(verbose_name='价格', max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(verbose_name='库存', blank=True, null=True)
    enabled = models.BooleanField(verbose_name='是否启用', default=True)

    class Meta:
        verbose_name = '商品规格'
        verbose_name_plural = '商品规格'
        app_label = 'mall_app'
        db_table = 'goods_spec'

    def __str__(self):
        return self.name
