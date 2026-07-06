from django.shortcuts import render
from django.views.generic import TemplateView

from home_module.models import Banner, Images
from product_module.models import Product


# Create your views here.




class HomeView(TemplateView):
    template_name = 'home_module/home_page.html'

    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['banners']=Banner.objects.filter(is_active=True)
        context['image']=Images.objects.filter(is_active=True).first()
        context['latest_product']=Product.objects.filter(is_active=True,in_future=False).order_by('-id')[:8]
        context['future_product']=Product.objects.filter(is_active=True,in_future=True).order_by('-id')[:8]
        return context
