from django.db import models


# Create your models here.


class Banner(models.Model):
    title = models.CharField(max_length=50, verbose_name='عنوان')
    description = models.TextField(verbose_name='توضیحات')
    image = models.ImageField(upload_to='images/banners', verbose_name='تصویر')
    is_active = models.BooleanField(verbose_name='فعال', default=False)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'بنر'
        verbose_name_plural = 'بنر ها'


class Images(models.Model):
    image_1 = models.ImageField(upload_to='images/home_images',verbose_name='تصویر1')
    image_2 = models.ImageField(upload_to='images/home_images',verbose_name='تصویر2')
    image_3 = models.ImageField(upload_to='images/home_images',verbose_name='تصویر3')
    image_4 = models.ImageField(upload_to='images/home_images',verbose_name='تصویر4')
    image_5 = models.ImageField(upload_to='images/home_images',verbose_name='تصویر5')
    is_active = models.BooleanField(default=False,verbose_name='فعال')

    class Meta:
        verbose_name = 'تصاویر سایت'
        verbose_name_plural = 'تصاویر سایت'


class SiteSettings(models.Model):
    about_us=models.TextField(verbose_name='درباره ی ما')
    email=models.EmailField(verbose_name='ایمیل')
    phone_number=models.IntegerField(verbose_name='شماره ی تماس')
    telegram_user_name=models.CharField(null=True,blank=True,verbose_name='نام کاربری تلگرام')
    github_user_name=models.CharField(null=True,blank=True,verbose_name='نام کاربری گیت هاب')
    linkedin_user_name=models.CharField(null=True,blank=True,verbose_name='نام کاربری لینکدین')
    is_active=models.BooleanField(verbose_name='فعال')

    def __str__(self):
        return self.email

    class Meta:
        verbose_name='تنظیمات سایت'
        verbose_name_plural='تنظیمات سایت'