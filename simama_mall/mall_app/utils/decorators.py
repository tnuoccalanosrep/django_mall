from functools import wraps
import json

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