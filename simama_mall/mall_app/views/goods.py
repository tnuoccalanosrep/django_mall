from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from mall_app.models.goods import Goods

@require_POST
@csrf_exempt
def list(request):
    goods = [b.toDict() for b in Goods.objects.all()]
    result = {
        'code':'200',
        'data': goods,
        'msg': '操作成功'
        }
    return JsonResponse(result)