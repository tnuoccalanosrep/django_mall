import json
from django.http import JsonResponse
from django.views.decorators.http import require_POST, require_GET
from django.views.decorators.csrf import csrf_exempt
from mall_app.models.user import User
from mall_app.models.user_wechat_info import UserWechatInfo
from mall_app.utils.enums import DictResult


@require_POST
@csrf_exempt
def login(request):
    result = DictResult.Success.value
    if str(request.body).strip() != '':
        data = json.loads(request.body)
        if data.__contains__('open_id'):
            info = UserWechatInfo.objects.filter(open_id=data['open_id']).values('user_id').first()
            if info is not None:
                user = User.objects.filter(pk=int(info['user_id'])).values('id', 'name', 
                'nickname', 'avatar', 'avatar_thumb', 'mobile').first()
                if user is not None:
                    result['data'] = user
                    return JsonResponse(result)
    result = DictResult.Error.value
    result['data'] = '参数有误'
    return JsonResponse(result)
