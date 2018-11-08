import json
from django.http import JsonResponse
from django.views.decorators.http import require_POST, require_GET
from django.views.decorators.csrf import csrf_exempt

from mall_app.models.goods import Goods
from mall_app.models.goods_spec import GoodsSpec
from mall_app.models.order import Order
from mall_app.models.order_detail import OrderDetail
from mall_app.models.user import User
from mall_app.models.address import Address

from mall_app.utils.enums import DictResult
from mall_app.utils.decorators import json_page_params, auth

@require_POST
@csrf_exempt
@auth
def order_create(request, **kwargs):
    """
    cart_list: [...item]
    address_id: 地址id
    cart_list.item: {
        goods_id:
        buy_num:
        goods_spec_id:
    }
    """
    user = User.objects.filter(pk=kwargs['user_id']).first()
    if not user:
        return JsonResponse(DictResult.ParamError.value)
    if not request.body:
        return JsonResponse(DictResult.ParamError.value)
    params = json.loads(request.body)
    cart_list = params['cart_list']
    total_price = 0
    payable = 0
    order_details = []
    for item in cart_list:
        order_detail = init_order_detail(item)
        if not order_detail:
            return JsonResponse(DictResult.ParamError.value)
        order_detail.user = user
        total_price += order_detail.total_price
        payable += order_detail.payable
        order_details.append(order_detail)
    address = Address.objects.filter(pk=params['address_id']).first()
    if not address:
        return JsonResponse(DictResult.ParamError.value)
    order = Order(user=user, order_no=create_order_no(),
                  address=address, price=total_price, status=0)
    # 订单运费暂时设置为0
    order.carriage = 0
    # 应付金额 = price + carriage
    order.payable = order.price + order.carriage
    order.save()
    for item in order_details:
        item.order = order
        item.save()
    DictResult.Success.value['data'] = Order.objects.values().filter(pk=order.id).first()
    return JsonResponse(DictResult.Success.value)

def init_order_detail(item):
    """
    构建订单详情
    """
    goods = Goods.objects.filter(pk=item['goods_id']).first()
    if not goods:
        return None
    order_detail = OrderDetail(goods=goods, goods_name=goods.name,
                               goods_summary=goods.summary, goods_img=goods.img,
                               goods_imgs=goods.imgs, goods_content=goods.content,
                               goods_price=goods.price, goods_origin_price=goods.origin_price,
                               amount=item['buy_num'], price=goods.price,
                               total_price=goods.price * item['buy_num'],
                               payable=goods.price * item['buy_num'], status=0)
    if item.__contains__('goods_spec_id'):
        goods_spec = GoodsSpec.objects.filter(pk=item['goods_spec_id']).first()
        if not goods_spec:
            return None
        order_detail.goods_spec = goods_spec
        order_detail.price = goods_spec.price ## 商品单价用goods_spec.price
        order_detail.goods_spec_name = goods_spec.name
        order_detail.total_price = order_detail.price * item['buy_num'] # 商品总价
        order_detail.payable = order_detail.price * item['buy_num'] # 应付金额
    return order_detail

def create_order_no():
    """
    创建订单号
    """
    import time
    now = time.time()
    return time.strftime('100%Y%m%d%H%M%S', time.localtime(now)) + str(now).split('.')[1]

@require_POST
@csrf_exempt
@json_page_params
@auth
def list(request, page_num, page_size, **kwargs):
    user = User.objects.filter(pk=kwargs['user_id']).first()
    if not user:
        return JsonResponse(DictResult.AuthError.value)
    if not kwargs.__contains__('status'):
        return JsonResponse(DictResult.ParamError.value)
    total = Order.objects.find_total(**kwargs)
    if total == 0 or not total:
        return JsonResponse(DictResult.NoMore.value)
    orders = Order.objects.find_paged(page_num, page_size, **kwargs)
    if not orders:
        return JsonResponse(DictResult.NoMore.value)
    for order in orders:
        details = OrderDetail.objects.find_by_order_id(order['id'])
        amount = 0
        for detail in details:
            amount += detail['amount']
        order['amount'] = amount
        order['details'] = details
    DictResult.Success.value['data'] = {
        'list': orders,
        'total': total
    }
    return JsonResponse(DictResult.Success.value)

@require_GET
@csrf_exempt
@auth
def detail(request, id, **kwargs):
    """
    获取订单详情
    return:
    {
        "address": {
            "receiver_name",
            "mobile",
            "province",
            "city",
            "district",
            "detail"
        },
        "details": [{
            "id",
            "goods_id",
            "goods_name",
            "goods_summary",
            "goods_img",
            "amount",
            "total_price",
            "payable",
            "paid",
            "status",
        }],
        "order": {
            "order_no",
            "id",
            "price",
            "payable",
            "paid",
            "create_time",
            "update_time"
        }
    }
    """
    order = Order.objects.values('id', 'order_no', 'user_id', 'address_id', 'price',
                                 'payable', 'paid', 'carriage', 'create_time', 'update_time')\
                         .filter(pk=id)\
                         .first()
    if not order:
        return JsonResponse(DictResult.ParamError.value)
    if order['user_id'] != kwargs['user_id']:
        return JsonResponse(DictResult.AuthError.value)
    result = {
        'order': order
    }
    address = Address.objects.find_by_id(order['address_id'])
    result['address'] = address
    details = OrderDetail.objects.find_by_order_id(order['id'])
    result['details'] = details
    DictResult.Success.value['data'] = result
    return JsonResponse(DictResult.Success.value)
