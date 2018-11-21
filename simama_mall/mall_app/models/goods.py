from django.db import models
from ckeditor.fields import RichTextField
from . import base
from .goods_type import GoodsType
from mall_app.utils.qiniu_storage import QiniuStorage

class GoodsManager(models.Manager):
    """
    page_num: 页数
    page_size: 页面数据大小
    获取商品列表数据
    """
    def find_paged(self, page_num, page_size, **kwargs):
        offset = (page_num - 1) * page_size
        end = page_num * page_size
        result = super().filter(enabled=True)\
                      .order_by('-create_time')\
                      .values('id', 'summary', 'name', 'img', 'origin_price', 'price')
        if kwargs.__contains__('goods_type_id') and kwargs['goods_type_id']:
            result = result.filter(goods_type_id=kwargs['goods_type_id'])
        if kwargs.__contains__('keyword') and kwargs['keyword']:
            keyword = kwargs['keyword']
            result = result.filter(models.Q(name__contains=keyword) 
                                  | models.Q(summary__contains=keyword) 
                                  | models.Q(content__contains=keyword))
        if kwargs.__contains__('order_type') and kwargs['order_type']:
            result = result.order_by(kwargs['order_type'])
        return [d for d in result[offset : end]]

    def find_total(self, **kwargs):
        result = super().filter(enabled=True)
        if kwargs.__contains__('goods_type_id') and kwargs['goods_type_id']:
            result = result.filter(goods_type_id=kwargs['goods_type_id'])
        if kwargs.__contains__('keyword') and kwargs['keyword']:
            keyword = kwargs['keyword']
            result = result.filter(models.Q(name__contains=keyword) 
                                  | models.Q(summary__contains=keyword) 
                                  | models.Q(content__contains=keyword))
        if kwargs.__contains__('order_type') and kwargs['order_type']:
            result = result.order_by(kwargs['order_type'])
        return result.count()

    def search_name_by_keyword(self, keyword):
        result = super().filter(models.Q(name__contains=keyword) 
                               | models.Q(summary__contains=keyword) 
                               | models.Q(content__contains=keyword))\
                               .order_by('-create_time')\
                               .values('id', 'name', 'summary')
        return [d for d in result]

class Goods(models.Model):
    goods_type = models.ForeignKey(GoodsType, verbose_name='商品类型',
                                   on_delete=models.SET_NULL, null=True, blank=True)
    code = models.CharField(max_length=50, verbose_name='商品编码')
    name = models.CharField(max_length=100, verbose_name='商品名称')
    summary = models.CharField(max_length=100, verbose_name='商品简介', blank=True)
    img = models.ImageField(verbose_name='原图', max_length=200, storage=QiniuStorage())
    thumb = models.CharField(verbose_name='商品缩略图', blank=True, max_length=200)
    imgs = models.TextField(verbose_name='商品多角度图片', blank=True, default='')
    thumbs = models.TextField(verbose_name='商品多图缩略图', blank=True, default='')
    content = RichTextField(verbose_name='商品详情', blank=True, default='')
    origin_price = models.DecimalField(verbose_name='商品原价', max_digits=10, decimal_places=2,
                                       default=0, blank=True, null=True)
    price = models.DecimalField(verbose_name='商品现价', max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(verbose_name='库存', blank=True, null=True)
    sold = models.PositiveIntegerField(verbose_name='已售', blank=True, null=True, default=0)
    create_time = models.DateTimeField(verbose_name='创建时间', auto_now_add=True)
    update_time = models.DateTimeField(verbose_name='更新时间', auto_now=True)
    enabled = models.BooleanField(verbose_name='启用/禁用', default=True)
    is_recommend = models.BooleanField(verbose_name='是否推荐', default=False)
    objects = GoodsManager()

    class Meta:
        verbose_name = '商品'
        verbose_name_plural = '商品管理'
        app_label = 'mall_app'
        db_table = 'goods'

    def __str__(self):
        return self.name
