from django.db import models

from account_module.models import User


# Create your models here.

class ProductBrand(models.Model):
    title=models.CharField(max_length=50,verbose_name='عنوان')
    url_title=models.SlugField(max_length=50,verbose_name='عنوان در url')
    is_active=models.BooleanField(verbose_name='فعال')

    def __str__(self):
        return self.title


    class Meta:
        verbose_name='برند محصول'
        verbose_name_plural='برند های محصول'


class ProductColor(models.Model):
    title=models.CharField(max_length=50,verbose_name='عنوان')
    url_title=models.SlugField(max_length=50,verbose_name='عنوان در url')
    is_active=models.BooleanField(verbose_name='فعال')

    def __str__(self):
        return self.title


    class Meta:
        verbose_name='رنگ محصول'
        verbose_name_plural='رنگ های محصول'


class Product(models.Model):
    title=models.CharField(max_length=200,verbose_name='عنوان')
    slug=models.SlugField(verbose_name='اسلاگ')
    brand=models.ForeignKey(ProductBrand,on_delete=models.CASCADE,verbose_name='برند',null=True)
    color=models.ForeignKey(ProductColor,on_delete=models.CASCADE,verbose_name='رنگ',null=True)
    original_price=models.IntegerField(verbose_name='قیمت اصلی')
    discounted_price=models.IntegerField(verbose_name='قیمت تخفیف')
    image=models.ImageField(upload_to='images/products',verbose_name='تصویر')
    short_description=models.CharField(max_length=300,verbose_name='توضیحات کوتاه')
    description=models.TextField(verbose_name='توضیحات',null=True)
    is_active=models.BooleanField(verbose_name='فعال')
    in_future = models.BooleanField(verbose_name='در آینده', default=False)

    def __str__(self):
        return f'{self.title} / {self.original_price}'


    class Meta:
        verbose_name='محصول'
        verbose_name_plural='محصولات'

    def detail_url(self):
        return f'/products/{self.slug}/'


class DetailImage(models.Model):
    product=models.ForeignKey(Product,on_delete=models.CASCADE,verbose_name='محصول',null=True)
    image=models.ImageField(upload_to='images/product_detail',verbose_name='تصویر')
    is_active = models.BooleanField(verbose_name='فعال',default=False)

    class Meta:
        verbose_name='تصویر جزئیات'
        verbose_name_plural='تصاویر جزئیات'

    def __str__(self):
        return str(self.product)


class ProductSpecification(models.Model):
    product=models.ForeignKey(Product,on_delete=models.CASCADE,verbose_name='محصول')
    width=models.CharField(max_length=300,verbose_name='عرض')
    height=models.CharField(max_length=300,verbose_name='ارتفاع')
    depth=models.CharField(max_length=300,verbose_name='عمق')
    weight=models.CharField(max_length=300,verbose_name='وزن')
    quality_checking=models.CharField(max_length=300,verbose_name='برسی کیفیت')
    freshness_duration=models.CharField(max_length=300,verbose_name='مدت زمان تازگی')
    when_packeting=models.CharField(max_length=300,verbose_name='هنگام بسته بندی')
    each_box_contains=models.CharField(max_length=300,verbose_name='هر جعبه شامل')
    is_active=models.BooleanField(verbose_name='فعال',default=False)


    def __str__(self):
        return str(self.product)


    class Meta:
        verbose_name='توضیحات محصول'
        verbose_name_plural='توضیحات محصولات'


class ProductComment(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,verbose_name='کاربر')
    product=models.ForeignKey(Product,on_delete=models.CASCADE,verbose_name='محصول')
    message=models.TextField(verbose_name='پیام')

    def __str__(self):
        return f'{self.user} / {self.product}'


    class Meta:
        verbose_name='کامت محصول'
        verbose_name_plural='کامت های محصول'

