from django.db import models
from .user import User

class UserWechatInfoManager(models.Manager):
    def find_wechat_user(self, app_id, open_id):
        data = super().filter(open_id=open_id, app_id=app_id)
        if data:
            return data.values('user_id', 'union_id', 'authorized').first()
        return None

class UserWechatInfo(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='用户id')
    union_id = models.CharField(max_length=50, verbose_name='用户相关的unionId', null=True)
    app_id = models.CharField(max_length=50, verbose_name='应用的appId')
    open_id = models.CharField(max_length=50, verbose_name='对应的openId')
    authorized = models.BooleanField(verbose_name="是否已经授权", default=False)
    objects = UserWechatInfoManager()
    class Meta:
        verbose_name = '用户微信信息'
        verbose_name_plural = '用户信息管理（微信）'
        app_label = 'mall_app'
        db_table = 'user_wechat_info'

    def __str__(self):
        return self.user.name