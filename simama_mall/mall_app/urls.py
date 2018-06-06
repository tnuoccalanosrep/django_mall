from django.urls import path
from . import views

urlpatterns = [
    path('banner/list', views.BannerView.list),
]