import os
import jwt
from simama_mall.settings import BASE_DIR
from .singleton import Singleton

class JWTHelper(Singleton):

    def __init__(self):
        with open(os.path.join(BASE_DIR, 'pri.pem'), r'r') as f:
            self.pri_key = f.read().encode()
        with open(os.path.join(BASE_DIR, 'pub.pem'), r'r') as f:
            self.pub_key = f.read().encode()

    def encode(self, pay_load):
        """
        pay_load: a dictionary
        return: str
        """
        result = jwt.encode(pay_load, self.pri_key, algorithm='RS256')
        return result

    def decode(self, encode_str):
        result = jwt.decode(encode_str, self.pub_key, algorithm='RS256')
        return result
