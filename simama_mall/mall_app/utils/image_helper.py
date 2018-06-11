import os
from qiniu import Auth
from qiniu import BucketManager
from qiniu import put_file, etag, put_data
import time

class ImageHelper(object):
    
    def __init__(self, bucket_name='mall'):
        access_key = 'FHdCf2QMhR8Oigslv8Tpt089E-lq1Ri0vNGv2-vR'
        secret_key = 'UaRwJGIX8nvKiGAXb_uDisFr7ILA6tf3sB1na1vg'
        self.auth = Auth(access_key, secret_key)
        self.bucket_manger = BucketManager(self.auth)# 批量处理的时候会用上
        self.bucket_name = bucket_name
        self.prefix = 'http://p9y2s4mm8.bkt.clouddn.com/'

    
    
    def upload(self, filename, key=''):
        if key == '':
            key = filename
        if os.path.isfile(filename) == False:
            return {'error' : '"%s" is not a file'}
        ret, info = self.bucket_manger.stat(self.bucket_name, key)
        if ret != None and 'hash' in ret and ret['hash']:
            if ret['hash'] == etag(filename):
                return ret
            else:
                key = key.split('.')[0] + etag(filename)
        token = self.auth.upload_token(self.bucket_name, key, 3600)
        ret, info = put_file(token, key, filename)
        try:
            if ret['key'] == key and ret['hash'] == etag(filename):
                os.remove(filename)
        except Exception as e:
            return {'error': e}
        return ret

    def upload_file(self, file, key=''):
        url = ''
        try:
            if key == '':
                key = time.strftime(r'%Y%m%d%H%M%S.jpg', time.localtime())
            token = self.auth.upload_token(self.bucket_name, key, 3600)
            ret, info = put_data(token, key, file.read())
            if ret['key'] == key:
                url = self.prefix + key
                print(info)
        except Exception as e:
            print(e)
        return url

    def file_exists(self, name):
        ret, info = self.bucket_manger.stat(self.bucket_name, name)
        if ret != None and 'hash' in ret and ret['hash']:
            return True
        return False

    def delete(self, key):
        ret, info = self.bucket_manger.delete(self.bucket_name, key)
        assert ret == {}
        return ret