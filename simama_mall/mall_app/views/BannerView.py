from django.shortcuts import render
from django.http import JsonResponse
from django.http import HttpResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from mall_app.models.banner import Banner
from django.core import serializers

@require_POST
@csrf_exempt
def list(request):
    banners = Banner.objects.all()
    # result = {'total': len(banners), 
    # 'page_size': 0, 
    # 'page_num': 0,
    # 'data': serializers.serialize('json', banners)}
    return HttpResponse(serializers.serialize('json', banners), content_type="application/json")