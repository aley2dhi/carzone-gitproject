from django.contrib import admin
from .models import Car
from django.utils.html import format_html
# Register your models here.

class CarAdmin(admin.ModelAdmin):
    list_display = ('id', 'car_title', 'thumbnail', 'city', 'color', 'model', 'year', 'body_style', 'fuel_type','created_date', 'is_featured')
    list_display_links = ('car_title', 'thumbnail')
    list_editable = ('is_featured',)
    search_fields = ('car_title', 'city', 'model', 'body_style', 'fuel_type')
    list_filter = ('city', 'model', 'body_style', 'fuel_type')
    ordering = ('-created_date',)

    def thumbnail(self, object):
        return format_html('<img src="{}" width="40" style="border-radius:50px;"/>'.format(object.car_photo.url))

    thumbnail.short_description='photo'
admin.site.register(Car, CarAdmin)
