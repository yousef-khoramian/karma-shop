from django.contrib import admin
from . import models

# Register your models here.

class ProductAdmin(admin.ModelAdmin):
    list_display = ['title','slug','brand','color','original_price','is_active']
    list_editable = ['slug','brand','color','original_price','is_active']
    search_fields = ['title','original_price']
    autocomplete_fields = ['brand','color']
    list_per_page = 20


class DetailAdmin(admin.ModelAdmin):
    list_display = ['product','is_active']
    list_editable = ['is_active']


class ProductSpecificationAdmin(admin.ModelAdmin):
    list_display = ['product','width','height','is_active']
    list_editable = ['width','height','is_active']
    search_fields = ['title']
    list_per_page = 20


class ProductCommentAdmin(admin.ModelAdmin):
    list_display = ['user','product']
    readonly_fields = ['user','product','message']
    list_per_page = 20


class ProductBrandAdmin(admin.ModelAdmin):
    list_display = ['title','url_title','is_active']
    list_editable = ['url_title','is_active']
    search_fields = ['title','url_title']
    list_per_page = 20


class ProductColorAdmin(admin.ModelAdmin):
    list_display = ['title','url_title','is_active']
    list_editable = ['url_title','is_active']
    search_fields = ['title','url_title']
    list_per_page = 20


admin.site.register(models.Product,ProductAdmin)
admin.site.register(models.DetailImage,DetailAdmin)
admin.site.register(models.ProductSpecification,ProductSpecificationAdmin)
admin.site.register(models.ProductComment,ProductCommentAdmin)
admin.site.register(models.ProductBrand,ProductBrandAdmin)
admin.site.register(models.ProductColor,ProductColorAdmin)