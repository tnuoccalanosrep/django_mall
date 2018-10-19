import json
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from mall_app.models.address import Address
from mall_app.models.user import User
from mall_app.utils.enums import DictResult

@require_POST
@csrf_exempt
def add(request):
    """
    user_id : 用户id
    receiver_name : 收货人
    mobile ： 手机
    province : 省
    city : 市 
    district : 区
    is_default : 是否默认
    """
    if not request.body:
        return JsonResponse(DictResult.ParamError.value)
    params = json.loads(request.body)
    user = User.objects.get(pk=params['user_id'])
    if not user:
        return JsonResponse(DictResult.ParamError.value)
    if params.__contains__('region'):
        del params['region']
    address = Address(**params)
    address.user = user
    address.save()
    result = DictResult.Success.value
    result['data'] = Address.objects.values().get(pk=address.id)
    return JsonResponse(result)