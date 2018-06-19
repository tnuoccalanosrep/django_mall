from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from mall_app.models.goods import Goods
import json

@require_POST
@csrf_exempt
def list(request):
    body = json.loads(request.body)
    model = Goods()
    goods = [b.toDict() for b in model.getPaged(body['pageNum'], body['pageSize'])]
    result = {
        'code':'200',
        'data': goods,
        'msg': '操作成功'
        }
    return JsonResponse(result)