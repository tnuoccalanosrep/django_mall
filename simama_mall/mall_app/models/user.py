from django.db import models
from mall_app.utils.qiniu_storage import QiniuStorage

class UserManager(models.Manager):
    def find_by_id(self, id):
        user = super().filter(pk=int(id))
        if user:
            return user.values('id', 'name',
                               'nickname', 'sex', 'avatar', 'avatar_thumb', 'mobile').first()
        return None

class User(models.Model):
    name = models.CharField(verbose_name='用户名称', max_length=50, null=True)
    nickname = models.CharField(verbose_name='用户昵称', max_length=50, null=True)
    sex = models.SmallIntegerField(verbose_name='性别')
    avatar = models.ImageField(verbose_name='用户头像原图', storage=QiniuStorage(), max_length=200)
    avatar_thumb = models.CharField(max_length=200, verbose_name='用户头像缩略图', blank=True)
    mobile = models.CharField(verbose_name='手机', max_length=20, null=True)
    enabled = models.BooleanField(verbose_name='启用/禁用', default=True, blank=True)
    create_time = models.DateTimeField(verbose_name='创建时间', auto_now_add=True)
    update_time = models.DateTimeField(verbose_name='更新时间', auto_now=True)
    login_status = models.BooleanField(verbose_name='登录状态', default=False)
    objects = UserManager()

    class Meta:
        verbose_name = '用户'
        verbose_name_plural = '用户管理'
        app_label = 'mall_app'
        db_table = 'user'

    def __str__(self):
        return self.name
