from django.contrib import admin
from . import models

# Register your models here.


class OrderAdmin(admin.ModelAdmin):
    list_display = ['user','product','count','total_price']
    list_per_page = 20


admin.site.register(models.Order,OrderAdmin)