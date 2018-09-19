from django.http import JsonResponse
from django.views.decorators.http import require_POST, require_GET
from django.views.decorators.csrf import csrf_exempt
from mall_app.models.goods import Goods
from mall_app.models.goods_type import GoodsType
from mall_app.utils.decorators import json_page_params
from mall_app.utils.enums import DictResult
import json

@require_POST
@csrf_exempt
@json_page_params
def list(request, page_num, page_size, **kwargs):
    total = Goods.objects.count()
    result = DictResult.NoMore.value
    if total > 0:
        goods = Goods.objects.page_simple_list(page_num, page_size, **kwargs)
        if goods != None and len(goods) > 0:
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
    goods = Goods.objects.values().get(pk=id)
    specs = Goods.objects.get(pk=id).specs.filter(enabled=True).values('id', 'name', 'price', 'stock')
    if specs is not None and len(specs) > 0:
        goods['specs'] = [spec for spec in specs]
    result = DictResult.NoMore.value
    if goods != None:
        result = DictResult.Success.value
        result['data'] = goods
    return JsonResponse(result)

@require_GET
@csrf_exempt
def goods_type(request):
    result = DictResult.NoMore.value
    types = [d for d in GoodsType.objects.order_by('code').values('id', 'name')]
    if types != None and len(types) > 0:
        result = DictResult.Success.value
        result['data'] = types
    return JsonResponse(result)