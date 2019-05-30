from django.http import JsonResponse
from django.views.decorators.http import require_POST, require_GET
from django.views.decorators.csrf import csrf_exempt
from mall_app.models.goods import Goods
from mall_app.models.goods_type import GoodsType
from mall_app.utils.decorators import json_page_params
from mall_app.utils.enums import DictResult

import json
import redis
import threading

try:
    redis_client = redis.StrictRedis(host="111.230.71.170", port="6379", password="damn123!@#")
except Exception as e:
    print(e)
_lock = threading.Lock()


@require_POST
@csrf_exempt
@json_page_params
def list(request, page_num, page_size, **kwargs):
    total = Goods.objects.find_total(**kwargs);
    result = DictResult.NoMore.value
    if total > 0:
        goods = Goods.objects.find_paged(page_num, page_size, **kwargs)
        if goods and len(goods) > 0:
            result = DictResult.Success.value
            d = {
                'total': total,
                'list': goods
            }
            result['data'] = d
    return JsonResponse(result)

@require_GET
@csrf_exempt
def detail(request, id):
    goods = Goods.objects.values().filter(pk=id).first()
    specs = Goods.objects.filter(pk=id).first().specs.filter(enabled=True).values('id', 'name', 'price', 'stock')
    if specs and len(specs) > 0:
        goods['specs'] = [spec for spec in specs]
    result = DictResult.NoMore.value
    if goods:
        result = DictResult.Success.value
        result['data'] = goods
    return JsonResponse(result)

@require_GET
@csrf_exempt
def goods_type(request):
    result = DictResult.NoMore.value
    types = [d for d in GoodsType.objects.order_by('code').values('id', 'name', 'icon')]
    if types and len(types) > 0:
        result = DictResult.Success.value
        result['data'] = types
    return JsonResponse(result)

@require_POST
@csrf_exempt
def search(request):
    if not request.body:
        return JsonResponse(DictResult.ParamError.value)
    body = json.loads(request.body)
    if not body.__contains__('keyword'):
        return JsonResponse(DictResult.NoMore.value)
    goods = Goods.objects.search_name_by_keyword(body['keyword'])
    if goods:
        DictResult.Success.value['data'] = goods
        return JsonResponse(DictResult.Success.value)
    return JsonResponse(DictResult.NoMore.value)

@require_GET
@csrf_exempt
def consume(request):
    return JsonResponse(DictResult.Success.value)


def consume_goods():
    pipe = redis_client.pipeline()
    with _lock:
        pipe.get('goods_num')
        val = int(pipe.execute()[0])
        if val > 0:
            val -= 1
        else:
            return JsonResponse(DictResult.Error.value)
        pipe.set('goods_num', val).execute()
    return JsonResponse(DictResult.Success.value)