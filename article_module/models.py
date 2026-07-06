from django.db import models
from account_module.models import User
from jalali_date import date2jalali,datetime2jalali

# Create your models here.


class Article(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,verbose_name='کاربر')
    title=models.CharField(max_length=100,verbose_name='عنوان')
    slug=models.SlugField(verbose_name='اسلاگ',null=True)
    image=models.ImageField(upload_to='images/articles',verbose_name='تصویر')
    short_description=models.CharField(max_length=500,verbose_name='توضیحات کوتاه')
    description=models.TextField(verbose_name='توضیحات')
    create_date=models.DateField(auto_now_add=True,verbose_name='تاریخ')
    is_active=models.BooleanField(verbose_name='فعال')

    def __str__(self):
        return f'{self.user} / {self.title}'

    class Meta:
        verbose_name='مقاله'
        verbose_name_plural='مقالات'


    def detail_url(self):
        return f'/articles/{self.slug}'


    def date(self):
        return date2jalali(self.create_date).strftime('%Y / %m / %d')

    def date_admin(self):
        return date2jalali(self.create_date).strftime('%d / %m / %Y')
    date_admin.short_description='تاریخ'


class ArticleComment(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,verbose_name='کاربر')
    article=models.ForeignKey(Article,on_delete=models.CASCADE,verbose_name='مقاله',related_name='comment')
    parent=models.ForeignKey('ArticleComment',on_delete=models.CASCADE,verbose_name='والد',blank=True,null=True)
    create_date_time=models.DateTimeField(auto_now_add=True,verbose_name='تاریخ / ساعت',null=True)
    message=models.TextField(verbose_name='پیام')

    def __str__(self):
        return f'{self.user} / {self.article}'


    class Meta:
        verbose_name='کامت مقاله'
        verbose_name_plural='کامت های مقاله'

    def date_time(self):
        return datetime2jalali(self.create_date_time).strftime('%Y / %m / %d / %H : %M')
