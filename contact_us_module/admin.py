from django.contrib import admin
from . import models

# Register your models here.


class ContactUsAdmin(admin.ModelAdmin):
    list_display = ['user_name','email','date']
    readonly_fields = ['user_name','email','message']
    list_per_page = 20
    search_fields = ['user_name','email']


admin.site.register(models.ContactUs,ContactUsAdmin)