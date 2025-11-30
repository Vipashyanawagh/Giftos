from django.contrib import admin
from .models import ImageUploader

# Register your models here.

class ImageUploaderModelAdmin(admin.ModelAdmin):
    list_display=['photo','date']