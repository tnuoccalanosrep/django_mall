import json
from django.http import JsonResponse
from django.views.decorators.http import require_POST, require_GET
from django.views.decorators.csrf import csrf_exempt
from mall_app.models.user import User
from mall_app.models.user_wechat_info import UserWechatInfo
from mall_app.utils.enums import DictResult
from mall_app.utils.jwt_helper import JWTHelper


@require_POST
@csrf_exempt
def login(request):
    result = DictResult.Success.value
    if str(request.body).strip() != '':
        data = json.loads(request.body)
        if data.__contains__('open_id'):
            info = UserWechatInfo.objects.find_user_id_by_open_id(data['open_id'])
            if info is not None:
                user = User.objects.find_by_id(info['user_id'])
                if user is not None:
                    user['token'] = gen_token(user['id'])
                    user['authorized'] = True
                    result['data'] = user
                    return JsonResponse(result)
            else :
                return JsonResponse({'authorized': False, 'open_id': data['open_id']})
    result = DictResult.Error.value
    result['data'] = '参数有误'
    return JsonResponse(result)

def gen_token(user_id):
    jwt_helper = JWTHelper()
    token = jwt_helper.encode({'user_id': user_id})
    return token.decode()