from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from mall_app.models.banner import Banner

@require_POST
@csrf_exempt
def list(request):
    banners = [b for b in Banner.objects.values('id', 'img')]
    result = {
        'code':'200',
        'data': banners,
        'msg': '操作成功'
        }
    return JsonResponse(result)
