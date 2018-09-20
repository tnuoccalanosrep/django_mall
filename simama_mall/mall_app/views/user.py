import json
from django.http import JsonResponse
from django.views.decorators.http import require_GET
from django.views.decorators.csrf import csrf_exempt
from mall_app.models.user import User
from mall_app.models.user_wechat_info import UserWechatInfo
from mall_app.utils.enums import DictResult
from mall_app.utils.jwt_helper import JWTHelper
from mall_app.utils import random_util
from simama_mall.settings import APP_ID, APP_SEC, DEFAULT_AVATAR


@require_GET
@csrf_exempt
def login(request, code):
    result = DictResult.Success.value
    app_id = request.META.get('HTTP_APPID')
    if app_id is None:
        return JsonResponse(DictResult.RequireAppId.value)
    open_id = get_open_id(code)
    info = UserWechatInfo.objects.find_wechat_user(app_id, open_id)
    if info is not None:
        user = User.objects.find_by_id(info['user_id'])
        if user is not None:
            user['open_id'] = open_id
            user['token'] = gen_token(user['id'])
            user['authorized'] = True if info['union_id'] is not None and len(info['union_id']) > 0 else False
            result['data'] = user
    else:
        user = create_user(app_id, open_id)
        user['open_id'] = open_id
        user['token'] = gen_token(user['id'])
        user['authorized'] = False
        result['data'] = user
    return JsonResponse(result)

def create_user(app_id, open_id):
    user_name = '用户' + random_util.random_str(6)
    user = User(name=user_name, nickname=user_name, sex=1, 
    avatar=DEFAULT_AVATAR, avatar_thumb=DEFAULT_AVATAR)
    user.save()
    wechat_info = UserWechatInfo(user=user, app_id=app_id, open_id=open_id)
    wechat_info.save()
    return user.values()

def get_open_id(code):
    import requests
    url = 'https://api.weixin.qq.com/sns/jscode2session'
    param = {
        'appid': APP_ID,
        'secret': APP_SEC,
        'js_code': code,
        'grant_type': 'authorization_code'
    }
    try:
        result = requests.get(url, params=param)
        if result:
            data = json.loads(result.text)
            if data.__contains__('openid'):
                return data['openid']
    except Exception as e:
        print(e)
    return ''
    

def gen_token(user_id):
    jwt_helper = JWTHelper()
    token = jwt_helper.encode({'user_id': user_id})
    return token.decode()