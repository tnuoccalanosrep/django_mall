import json
from django.http import JsonResponse
from django.views.decorators.http import require_GET, require_POST
from django.views.decorators.csrf import csrf_exempt
from mall_app.utils.decorators import authentication
from mall_app.models.user import User
from mall_app.models.user_wechat_info import UserWechatInfo
from mall_app.utils.enums import DictResult
from mall_app.utils.jwt_helper import JWTHelper
from mall_app.utils import random_util
from simama_mall.settings import APP_ID, APP_SEC, DEFAULT_AVATAR


@require_GET
@csrf_exempt
def login(request, code):
    """
    param: code
    通过code获取open_id， 实现快速登录
    """
    result = DictResult.Success.value
    app_id = request.META.get('HTTP_APPID')
    if app_id is None:
        return JsonResponse(DictResult.RequireAppId.value)
    # 获取微信登录信息
    login_info = get_login_info(code)
    print('session_key = {}'.format(login_info['session_key']))
    open_id = login_info['openid']
    info = UserWechatInfo.objects.find_wechat_user(app_id, login_info['openid'])
    user = {}
    if info is not None:
        user = User.objects.find_by_id(info['user_id'])
    else:
        user = create_user(app_id, open_id)
        info = {'authorized': False}
    user['open_id'] = open_id
    user['token'] = gen_token(user['id'], login_info['session_key'])
    user['authorized'] = info['authorized']
    result['data'] = user
    return JsonResponse(result)

@require_POST
@csrf_exempt
@authentication
def sync(request, **kwargs):
    # request.body = {'iv', 'encrypted_data'}
    if not request.body:
        return JsonResponse(DictResult.Error.value)
    data = json.loads(request.body)
    if not data['iv'] or not data['encrypted_data']:
        return JsonResponse(DictResult.Error.value)
    app_id = request.META.get('HTTP_APPID')
    if app_id is None:
        return JsonResponse(DictResult.RequireAppId.value)
    user_info = get_wechat_user_info(data, app_id, kwargs['session_key'])
    user = User.objects.get(pk=kwargs['user_id'])
    if user:
        update_user(user, user_info)
        union_id = user_info['unionId'] if user_info.__contains__('unionId') else None
        update_user_wechat_info(user_info['openId'], app_id, union_id)
        result = DictResult.Success.value
        result['data'] = {'union_id': union_id}
        return JsonResponse(result)
    return JsonResponse(DictResult.Error.value)


##############----------------private method------------------################
def create_user(app_id, open_id):
    """
    param: app_id, open_id
    生成随机用户
    """
    user_name = '用户' + random_util.random_str(6)
    user = User(name=user_name, nickname=user_name, sex=1,
                avatar=DEFAULT_AVATAR, avatar_thumb=DEFAULT_AVATAR)
    user.save()
    wechat_info = UserWechatInfo(user=user, app_id=app_id, open_id=open_id)
    wechat_info.save()
    result = {
        'id': user.id, 
        'avatar': user.avatar, 
        'avatar_thumb': user.avatar_thumb, 
        'nickname': user.nickname,
        'name': user.name,
        'sex': user.sex
    }
    return result

def get_login_info(code):
    """
    获取微信登录信息，包括open_id和session_key
    """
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
                return data
    except Exception as e:
        print(e)
    return ''

def gen_token(user_id, session_key):
    """
    param: user_id, session_key
    生成token(user_id + 微信的session_key)
    """
    jwt_helper = JWTHelper()
    token = jwt_helper.encode({'user_id': user_id, 'session_key': session_key})
    return token.decode()

def get_wechat_user_info(data, app_id, session_key):
    from mall_app.utils.wechat_helper import WechatHelper
    helper = WechatHelper(app_id, session_key)
    return helper.decrypt(data['encrypted_data'], data['iv'])

def update_user(user, user_info):
    """
    更新用户数据
    """
    user.avatar = user_info['avatarUrl']
    user.avatar_thumb = user_info['avatarUrl']
    user.sex = user_info['gender']
    user.nickname = user_info['nickName']
    user.save()

def update_user_wechat_info(open_id, app_id, union_id):
    """
    更新union_id
    """
    data = UserWechatInfo.objects.filter(open_id=open_id, app_id=app_id).first()
    if data:
        data.union_id = union_id
        data.authorized = True
        data.save()
