from django.db import models
from .order import Order
from .goods import Goods
from .user import User
from .goods_spec import GoodsSpec


class OrderDetailManager(models.Manager):
    def find_by_order_id(self, order_id):
        """
        查找订单详情(基础数据)
        """
        result = super().filter(order_id=order_id).values('id', 'order_id', 'goods_id', 'goods_name', 'goods_summary',
                                                          'goods_spec_name', 'goods_img', 'amount', 'total_price', 'status')
        return [d for d in result]


class OrderDetail(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, verbose_name='订单Id')
    goods = models.ForeignKey(Goods, on_delete=models.DO_NOTHING, verbose_name='商品id')
    user = models.ForeignKey(User, on_delete=models.DO_NOTHING, verbose_name='用户id')
    goods_name = models.CharField(max_length=100, verbose_name='商品名称', blank=True)
    goods_summary = models.CharField(max_length=100, verbose_name='商品简介', blank=True)
    goods_img = models.CharField(verbose_name='原图', max_length=200, blank=True, default='')
    goods_imgs = models.TextField(verbose_name='商品多角度图片', blank=True, default='')
    goods_content = models.TextField(verbose_name='商品详情', blank=True, default='')
    goods_spec = models.ForeignKey(GoodsSpec, on_delete=models.DO_NOTHING, verbose_name='商品属性',
                                   null=True, blank=True)
    goods_spec_name = models.CharField(verbose_name='规格名称', max_length=200, blank=True)
    goods_origin_price = models.DecimalField(verbose_name='商品原价', max_digits=10, decimal_places=2,
                                             default=0, blank=True, null=True)
    goods_price = models.DecimalField(verbose_name='商品现价', max_digits=10, decimal_places=2,
                                      default=0, blank=True, null=True)
    amount = models.PositiveIntegerField(verbose_name='商品数量')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='单价')
    total_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='总价')
    payable = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='应付金额', null=True)
    paid = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='实付金额', null=True)
    status = models.SmallIntegerField(verbose_name='订单详情状态', default=0) # 0: 待支付 1: 已支付 2: 已完成 3: 已取消 4: 已关闭
    create_time = models.DateTimeField(verbose_name='创建时间', auto_now_add=True)
    update_time = models.DateTimeField(verbose_name='更新时间', auto_now=True)
    objects = OrderDetailManager()

    class Meta:
        verbose_name = '订单详情'
        verbose_name_plural = '订单详情管理'
        app_label = 'mall_app'
        db_table = 'order_detail'

    def __str__(self):
        return self.goods.name
