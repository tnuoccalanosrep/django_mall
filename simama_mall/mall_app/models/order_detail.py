from django.db import models
from .order import Order
from .goods import Goods
from .goods_spec import GoodsSpec

class OrderDetail(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, verbose_name='订单Id')
    goods = models.ForeignKey(Goods, on_delete=models.DO_NOTHING, verbose_name='商品id')
    goods_spec = models.ForeignKey(GoodsSpec, on_delete=models.DO_NOTHING, verbose_name='商品属性', null=True, blank=True)
    amount = models.PositiveIntegerField(verbose_name='商品数量')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='单价')
    total_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='总价')
    payable = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='应付金额', null=True)
    paid = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='实付金额', null=True)
    status = models.SmallIntegerField(verbose_name='订单详情状态', default=0) # 0: 未支付 1：代付款 2：已支付
    creaet_time = models.DateTimeField(verbose_name='创建时间', auto_now_add=True)
    update_time = models.DateTimeField(verbose_name='更新时间', auto_now=True)

    class Meta:
        verbose_name = '订单详情'
        verbose_name_plural = '订单详情管理'
        app_label = 'mall_app'
        db_table = 'order_detail'

    def __str__(self):
        return self.goods.name
