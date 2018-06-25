from functools import wraps
import json

def json_page_params(func):
    @wraps(func)
    def inner(request, *args, **kwargs):
        body = json.loads(request.body)
        if body is None:
            body = {
                "page_num": 1,
                "page_size": 2
            }
        if body['page_num'] is None or int(body['page_num']) < 1:
            body['page_num'] = 1
        if body['page_size'] is None or int(body['page_size']) < 1:
            body['page_size'] = 2
        kwargs = body
        return func(request, *args, **kwargs)
    return inner