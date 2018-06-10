import time
from django.core.files.storage import Storage
from qiniu import Auth
from qiniu import BucketManager
from qiniu import etag, put_data
from simama_mall.settings import MEDIA_ROOT

class QiniuStorage(Storage):

    def __init__(self, bucket_name='mall'):
        access_key = 'FHdCf2QMhR8Oigslv8Tpt089E-lq1Ri0vNGv2-vR'
        secret_key = 'UaRwJGIX8nvKiGAXb_uDisFr7ILA6tf3sB1na1vg'
        self.prefix = 'http://p9y2s4mm8.bkt.clouddn.com/'
        self.auth = Auth(access_key, secret_key)
        self.bucket_manger = BucketManager(self.auth)# 批量处理的时候会用上
        self.bucket_name = bucket_name

    def _save(self, name, content):
        url = ''
        try:
            key = time.strftime(r'%Y%m%d%H%M%S.jpg', time.localtime())
            token = self.auth.upload_token(self.bucket_name, key, 3600)
            ret, info = put_data(token, key, content.read())
            if ret['key'] == key:
                url = self.prefix + key
        except Exception as e:
            print('_save exception:', e)
        return url

    def exists(self, name):
        try:
            ret, info = self.bucket_manger.stat(self.bucket_name, name)
            if ret != None and 'hash' in ret and ret['hash']:
                return True
        except Exception as e:
            print('exist：异常->', e)
        return False
    
    def url(self, name):
        return name