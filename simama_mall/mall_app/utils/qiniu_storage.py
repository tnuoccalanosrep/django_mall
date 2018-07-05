import time
from django.core.files.storage import Storage
from .image_helper import ImageHelper
from django.utils.deconstruct import deconstructible

@deconstructible
class QiniuStorage(Storage):

    def __init__(self):
        self.uploader = ImageHelper()
        
    def _save(self, name, content):
        return self.uploader.upload_file(content)

    def exists(self, name):
        return self.uploader.file_exists(name)
    
    def url(self, name):
        return name