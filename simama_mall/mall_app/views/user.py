import json
from django.http import JsonResponse
from django.views.decorators.http import require_GET
from django.views.decorators.csrf import csrf_exempt
from mall_app.models.user import User
from mall_app.models.user_wechat_info import UserWechatInfo
from mall_app.utils.enums import DictResult
from mall_app.utils.jwt_helper import JWTHelper
from simama_mall.settings import APP_ID, APP_SEC


@require_GET
@csrf_exempt
def login(request, code):
    result = DictResult.Success.value
    wechat_result = get_open_id(code)
    open_id = wechat_result['openid']
    info = UserWechatInfo.objects.find_user_id_by_open_id(open_id)
    if info is not None:
        user = User.objects.find_by_id(info['user_id'])
        if user is not None:
            user['open_id'] = open_id
            user['token'] = gen_token(user['id'])
            user['authorized'] = True
            result['data'] = user
    else:
        result['data'] = {'authorized': False, 'open_id': open_id}
    return JsonResponse(result)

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
            print(data)
        return str(result)
    except Exception as e:
        print(e)
        return ''
    

def gen_token(user_id):
    jwt_helper = JWTHelper()
    token = jwt_helper.encode({'user_id': user_id})
    return token.decode()