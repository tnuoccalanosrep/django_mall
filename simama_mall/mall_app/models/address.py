from django.db import models, connection
from .user import User
class AddressManager(models.Manager):
    def find_paged(self, page_num, page_size, **kwargs):
        """
        page_num: 页数
        page_size: 页面数据大小
        获取商品列表数据
        """
        offset = (page_num - 1) * page_size
        end = page_num * page_size
        result = super().filter(user_id=kwargs['user_id'])\
                        .order_by('-create_time')\
                        .values('id', 'receiver_name', 'mobile', 'province',
                                'city', 'district', 'detail', 'is_default')
        return [d for d in result[offset : end]]

    def reset_default_address(self, user_id):
        """
        重置默认地址
        """
        with connection.cursor() as cursor:
            cursor.execute('update address set is_default = 0 where user_id = {}'.format(user_id))

    def find_by_id(self, address_id):
        """
        根据id获取地址
        """
        return super().filter(pk=address_id)\
                      .values('receiver_name', 'mobile',
                              'province', 'city', 'district', 'detail')\
                      .first()

class Address(models.Model):
    user = models.ForeignKey(User, verbose_name='用户Id', on_delete=models.CASCADE)
    receiver_name = models.CharField(verbose_name='收货人', max_length=50)
    mobile = models.CharField(verbose_name='联系方式', max_length=20)
    province = models.CharField(verbose_name='省份', max_length=30)
    city = models.CharField(verbose_name='市', max_length=30)
    district = models.CharField(verbose_name='区', max_length=30)
    detail = models.CharField(verbose_name='详细地址', max_length=100)
    is_default = models.BooleanField(verbose_name='是否默认地址', default=False)
    create_time = models.DateTimeField(verbose_name='创建时间', auto_now_add=True)
    update_time = models.DateTimeField(verbose_name='更新时间', auto_now=True)
    objects = AddressManager()
    class Meta:
        verbose_name = '收货地址'
        verbose_name_plural = '收货地址管理'
        app_label = 'mall_app'
        db_table = 'address'

    def __str__(self):
        return self.detail
