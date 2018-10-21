import json
from django.http import JsonResponse
from django.views.decorators.http import require_POST, require_GET
from django.views.decorators.csrf import csrf_exempt
from mall_app.models.address import Address
from mall_app.models.user import User
from mall_app.utils.enums import DictResult
from mall_app.utils.decorators import json_page_params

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

@require_GET
@csrf_exempt
def delete(request, id):
    address = Address.objects.get(pk=id)
    if not address:
        return JsonResponse(DictResult.NotExist.value)
    result = address.delete()
    DictResult.Success.value['data'] = None
    DictResult.Error.value['data'] = None
    return JsonResponse(DictResult.Success.value) if result > 0 else JsonResponse(DictResult.Error.value)

@require_POST
@json_page_params
@csrf_exempt
def list(request, page_num, page_size, **kwargs):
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
@json_page_params
@csrf_exempt
def detail(request, id):
    address = Address.objects.values().get(pk=id)
    if not address:
        return JsonResponse(DictResult.NotExist.value)
    DictResult.Success.value['data'] = address
    return JsonResponse(DictResult.Success.value)