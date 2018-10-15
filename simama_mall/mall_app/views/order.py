from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from mall_app.models.goods import Goods
from mall_app.models.goods_spec import GoodsSpec
from mall_app.models.order import Order
from mall_app.models.order_detail import OrderDetail
from mall_app.utils.enums import DictResult
import json


@require_POST
@csrf_exempt
def order_create(request):
    """
    cart_list: [...item]
    user_id: 用户id
    cart_list.item: {
        goods_id:
        buy_num:
        goods_spec_id:
    }
    """
    if not request.body:
        return JsonResponse(DictResult.ParamError.value)
    order_details = []
    cart_list = json.loads(request.body)
    total_price = 0
    for item in cart_list:
        order_detail = init_order_detail(item)
        if not order_detail:
            return JsonResponse(DictResult.ParamError.value)
        total_price += order_detail.payable
        order_details.append(order_detail)
    

def init_order_detail(item):
    goods = Goods.objects.get(pk=item.goods_id)
    if not goods:
        return None
    order_detail = OrderDetail(goods=goods, goods_name=goods.name,
                               goods_summary=goods.summary, goods_img=goods.img,
                               goods_imgs=goods.imgs, goods_content=goods.content,
                               goods_price=goods.price, goods_origin_price=goods.origin_price,
                               amount=item.buy_num, price=goods.price,
                               total_price=goods.price * item.buy_num,
                               payable=goods.price * item.buy_num)
    if item.goods_spec_id:
        goods_spec = GoodsSpec.objects.get(pk=item.goods_spec_id)
        if not goods_spec:
            return None
        order_detail.goods_spec = goods_spec
        order_detail.price = goods_spec.price ## 商品单价用goods_spec.price
        order_detail.total_price = order_detail.price * item.buy_num # 商品总价
        order_detail.payable = order_detail.price * item.buy_num # 应付金额
    return order_detail