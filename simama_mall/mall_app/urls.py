from django.urls import path
from . import views

urlpatterns = [
    path('banner/list', views.banner.list),
    ## 商品相关
    path('goods/list', views.goods.list),
    path('goods/<int:id>', views.goods.detail),
    path('goods/type', views.goods.goods_type),
    path('goods/search', views.goods.search),
    path('goods/consume', views.goods.consume),
    ## 用户相关
    path('user/login/<str:code>', views.user.login),
    path('user/sync', views.user.sync),
    ## 订单相关
    path('order/create', views.order.order_create),
    path('order/list', views.order.list),
    path('order/<int:id>', views.order.detail),
    ## 地址相关
    path('address/default', views.address.default),
    path('address/save', views.address.save),
    path('address/<int:id>', views.address.detail),
    path('address/delete/<int:id>', views.address.delete),
    path('address/list', views.address.list),
    path('address/detail/<int:id>', views.address.detail),
    path('address/default/set/<int:id>', views.address.set_default),
]