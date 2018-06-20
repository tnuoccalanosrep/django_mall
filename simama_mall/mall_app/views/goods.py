from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from mall_app.models.goods import Goods
from mall_app.utils.decorators import json_page_params
from mall_app.utils.enums import DictResult
import json

@require_POST
@csrf_exempt
@json_page_params
def list(request, page_num, page_size):
    total = Goods.objects.count()
    result = DictResult.NoMore.value
    if total > 0:
        goods = [g.to_dict() for g in Goods.objects.page_list(page_num, page_size)]
        if goods != None and len(goods) > 0:
            result = DictResult.Success.value
            d = {
                'total': total,
                'list': goods
            }
            result['data'] = d
        
    return JsonResponse(result)