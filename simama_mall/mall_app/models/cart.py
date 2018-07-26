from django.db import models
from .user import User
from .goods import Goods
from .goods_spec import GoodsSpec

class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='用户id')
    goods = models.ForeignKey(Goods, on_delete=models.CASCADE, verbose_name='商品id')
    goods_spec = models.ForeignKey(GoodsSpec, on_delete=models.CASCADE, verbose_name='商品属性id')
    amount = models.PositiveIntegerField(max_length=20, verbose_name='购买数量')
    price  = models.DecimalField(verbose_name='单价', max_digits=10, decimal_places=2)
    total_price = models.DecimalField(verbose_name='总价', max_digits=10, decimal_places=2)

    class Meta:
        verbose_name = '购物车'
        verbose_name_plural = '购物车管理'
        db_table = 'cart'
        app_label = 'mall_app'
    
    def __str__(self):
        return self.user.name