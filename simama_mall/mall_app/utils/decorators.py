from django.http import JsonResponse
from functools import wraps
import json
from .enums import DictResult
from .jwt_helper import JWTHelper

def json_page_params(func):
    @wraps(func)
    def inner(request, *args, **kwargs):
        if request.body != b'':
            body = json.loads(request.body)
            if body.__contains__('page_num') is False or int(body['page_num']) < 1:
                body['page_num'] = 1
            if body.__contains__('page_size') is False or int(body['page_size']) < 1:
                body['page_size'] = 3
            kwargs = body
        return func(request, *args, **kwargs)
    return inner

def authentication(func):
    @wraps(func)
    def inner(request, *args, **kwargs):
        token = request.META.get('HTTP_AUTH')
        if token is None:
            return JsonResponse(DictResult.TokenError.value)
        else:
            jwt = JWTHelper()
            d = jwt.decode(token)
            if d is not None:
                kwargs['user_id'] = d['user_id']
                kwargs['session_key'] = d['session_key']
        return func(request, *args, **kwargs)
    return inner