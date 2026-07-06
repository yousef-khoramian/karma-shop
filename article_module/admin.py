from django.contrib import admin
from . import models

# Register your models here.


class ArticleAdmin(admin.ModelAdmin):
    list_display = ['user','title','slug','date_admin','is_active']
    list_editable = ['title','slug','is_active']
    list_per_page = 20
    search_fields = ['title']


class ArticleCommentAdmin(admin.ModelAdmin):
    list_display = ['user','article','parent']
    list_per_page = 20
    readonly_fields = ['user','article','parent','message']

admin.site.register(models.Article,ArticleAdmin)
admin.site.register(models.ArticleComment,ArticleCommentAdmin)