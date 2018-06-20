from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from mall_app.models.goods import Goods
from mall_app.utils.decorators import json_page_params
import json

@require_POST
@csrf_exempt
@json_page_params
def list(request, page_num, page_size):
    total = Goods.objects.count()
    goods = [b.toDict() for b in  Goods.objects.page_list(page_num, page_size)]
    res = {
        "total": total,
        "list": goods,
        "pageNum": page_num,
        "pageSize": page_size
    }
    result = {
        'code':'200',
        'data': res,
        'msg': '操作成功'
        }
    return JsonResponse(result)