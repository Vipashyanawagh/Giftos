from django.contrib import admin
from django.urls import path
from django.conf.urls.static import static 
from django.conf import settings 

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
   
    path('contact',views.contact),
    
    path("images/",views.upload_image,name="upload_image_page"),
    path("delete/<int:image_id>/", views.delete_data, name="delete_data"),



]
if settings.DEBUG:

    urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
    # Staus work on superuser
    #ok status button ok mtlb dik rhi hai img status mtlb nhi dik ri