from django.contrib import admin
from . import models

# Register your models here.


class BannerAdmin(admin.ModelAdmin):
    list_display = ['title','is_active']
    list_editable = ['is_active']
    list_per_page = 20
    search_fields = ['title']


class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ['email','phone_number','is_active']
    list_editable = ['is_active']
    list_per_page = 20
    search_fields = ['email']


admin.site.register(models.Banner,BannerAdmin)
admin.site.register(models.Images)
admin.site.register(models.SiteSettings,SiteSettingsAdmin)