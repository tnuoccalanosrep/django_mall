from django.urls import path
from . import views

urlpatterns = [
    path('banner/list', views.banner.list),
    path('goods/list', views.goods.list),
    path('goods/<int:id>', views.goods.detail),
    path('goods/type', views.goods.goods_type),
    path('user/login/<str:code>', views.user.login),
    path('user/sync', views.user.sync),

    path('order/create', views.order.order_create),
]