from django.db import models
from .user import User
from .address import Address

class OrderManager(models.Manager):
    """
    page_num: 页数
    page_size: 页面数据大小
    kwargs:

    """
    def find_paged(self, page_num, page_size, **kwargs):
        offset = (page_num - 1) * page_size
        end = page_num * page_size
        result = super().order_by('-create_time')\
                        .values('id','user_id', 'address_id', 'order_no', 'status', 'price', 'create_time')
        status = int(kwargs['status'])
        if status >= 0:
            result = result.filter(status=status)
        return [d for d in result[offset : end]]
    
    def find_total(self, **kwargs):
        status = int(kwargs['status'])
        if status >= 0:
            return super().filter(status=status).count()
        return super().count()

class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='用户id')
    address = models.ForeignKey(Address, on_delete=models.CASCADE, verbose_name='地址')
    order_no = models.CharField(max_length=50, verbose_name='订单编号')
    status = models.SmallIntegerField(verbose_name='订单状态')  # 0: 待支付 1: 已支付 2: 已完成 3: 已取消 4: 已关闭
    price = models.DecimalField(verbose_name='订单价格', max_digits=10, decimal_places=2)
    payable = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='应付金额', null=True)
    paid = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='实付金额', null=True)
    carriage = models.DecimalField(verbose_name='运费', max_digits=10, decimal_places=2)
    create_time = models.DateTimeField(verbose_name='创建时间', auto_now_add=True)
    update_time = models.DateTimeField(verbose_name='更新时间', auto_now=True)
    objects = OrderManager()

    class Meta:
        verbose_name = '订单'
        verbose_name_plural = '订单管理'
        app_label = 'mall_app'
        db_table = 'order'
    
    def __str__(self):
        return self.user.name