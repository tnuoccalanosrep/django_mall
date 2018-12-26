import json
from django.http import JsonResponse
from django.views.decorators.http import require_POST, require_GET
from django.views.decorators.csrf import csrf_exempt
from mall_app.models.address import Address
from mall_app.models.user import User
from mall_app.utils.enums import DictResult
from mall_app.utils.decorators import json_page_params, auth

@require_POST
@csrf_exempt
@auth
def save(request, **kwargs):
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
    user = User.objects.filter(pk=kwargs['user_id']).first()
    if not user:
        return JsonResponse(DictResult.ParamError.value)
    if params.__contains__('region'):
        del params['region']
    address = Address(**params)
    address.user = user
    if params.__contains__('id'):
        t = Address.objects.filter(pk=params['id']).firts()
        if not t:
            return JsonResponse(DictResult.ParamError.value)
        address.create_time = t.create_time
    if address.is_default:
        Address.objects.reset_default_address(kwargs['user_id'])
    address.save()
    result = DictResult.Success.value
    result['data'] = None
    return JsonResponse(result)

@require_GET
@csrf_exempt
@auth
def delete(request, id, **kwargs):
    """
    通过id删除地址
    """
    address = Address.objects.filter(pk=id).first()
    if not address:
        return JsonResponse(DictResult.NotExist.value)
    if address.user.id != kwargs['user_id']:
        return JsonResponse(DictResult.AuthError.value)
    result = address.delete()
    DictResult.Success.value['data'] = None
    DictResult.Error.value['data'] = None
    return JsonResponse(DictResult.Success.value) if result[0] > 0 else JsonResponse(DictResult.Error.value)

@require_POST
@json_page_params
@csrf_exempt
@auth
def list(request, page_num, page_size, **kwargs):
    """
    分页查找地址信息
    """
    total = Address.objects.count()
    result = DictResult.NoMore.value
    if total > 0:
        address = Address.objects.find_paged(page_num, page_size, **kwargs)
        if address and len(address) > 0:
            result = DictResult.Success.value
            d = {
                'total': total,
                'list': address
            }
            result['data'] = d
    return JsonResponse(result)

@require_GET
@csrf_exempt
@auth
def detail(request, id, **kwargs):
    """
    查找地址详情
    """
    address = Address.objects.values().filter(pk=id).first()
    if not address:
        return JsonResponse(DictResult.NotExist.value)
    if address['user_id'] != kwargs['user_id']:
        return JsonResponse(DictResult.AuthError.value)
    DictResult.Success.value['data'] = address
    return JsonResponse(DictResult.Success.value)

@require_GET
@csrf_exempt
@auth
def default(request, **kwargs):
    """
    查找默认地址
    """
    address = Address.objects.values().filter(user_id=kwargs['user_id'], is_default=True).first()
    if not address:
        address = Address.objects.values().filter(user_id=kwargs['user_id'])\
                                          .order_by('-create_time').first()
    if address:
        DictResult.Success.value['data'] = address
        return JsonResponse(DictResult.Success.value)
    return JsonResponse(DictResult.NoMore.value)

@require_GET
@csrf_exempt
@auth
def set_default(request, id, **kwargs):
    """
    设置默认地址
    """
    address = Address.objects.values().filter(user_id=kwargs['user_id'], id=id).first()
    if not address:
        return JsonResponse(DictResult.NotExist.value)
    Address.objects.reset_default_address(kwargs['user_id'])
    address.set_default = True
    address.save()
    DictResult.Success.value['data'] = None
    return JsonResponse(DictResult.Success.value)
