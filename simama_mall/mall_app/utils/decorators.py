from functools import wraps
import json

def json_page_params(func):
    @wraps(func)
    def inner(request, *args, **kwargs):
        body = json.loads(request.body)
        if body is None:
            body = {
                "pageNum": 1,
                "pageSize": 2
            }
        if body['pageNum'] is None or int(body['pageNum']) < 1:
            body['pageNum'] = 1
        if body['pageSize'] is None or int(body['pageSize']) < 1:
            body['pageSize'] = 2
        kwargs['page_num'] = int(body['pageNum'])
        kwargs['page_size'] = int(body['pageSize'])
        return func(request, *args, **kwargs)
    return inner