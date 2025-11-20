from django.contrib import admin
from django.urls import path

from giftApp import views   # ✅ FIXED

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('index/', views.index),
    path('shop/', views.shop),
    path('why/', views.why),
    path('testimonial/', views.testimonial),
    path('contact/', views.contact),
    path('login/', views.login, name='login'),
    path('regis/', views.regis, name='regis'),
    path('userdtl/', views.userdtl, name='userdtl'),
]
