from django.db import models
from ckeditor.fields import RichTextField
from . import base
from .goods_type import GoodsType
from mall_app.utils.qiniu_storage import QiniuStorage

class Goods(models.Model, base.BaseModel):
    goods_type = models.ForeignKey(GoodsType, verbose_name='商品类型', on_delete=models.SET_NULL, null=True)
    code = models.CharField(max_length=50, verbose_name='商品编码')
    name = models.CharField(max_length=100, verbose_name='商品名称')
    summary = models.CharField(max_length=100, verbose_name='商品简介', blank=True)
    img = models.ImageField(verbose_name='原图', max_length=200, storage=QiniuStorage())
    thumb = models.CharField(verbose_name='商品缩略图', blank=True, max_length=200)
    imgs = models.TextField(verbose_name='商品多角度图片', blank=True, default='')
    thumbs = models.TextField(verbose_name='商品多图缩略图', blank=True, default='')
    content = RichTextField(verbose_name='商品详情', blank=True, default='')
    origin_price = models.FloatField(verbose_name='商品原价', default=0)
    price = models.FloatField(verbose_name='商品现价')
    enable = models.BooleanField(verbose_name='启用/禁用', default=True)
    is_recommend = models.BooleanField(verbose_name='是否推荐', default=False)
    class Meta:
        app_label = 'mall_app'
        db_table = 'goods'
    def __str__(self):
        return self.name
    def toDict(self):
        d = super().toDict()
        d['goods_type'] = d['goods_type'].id
        return d
