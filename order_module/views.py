from django.contrib.auth.decorators import login_required
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render
from django.utils.decorators import method_decorator
from django.views.generic import TemplateView

from order_module.models import Order


# Create your views here.

@method_decorator(login_required,'dispatch')
class UserBasketView(TemplateView):
    template_name = 'order_module/user_basket_page.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        orders = Order.objects.filter(user_id=self.request.user.id)
        total_price = 0
        for order in orders:
            total_price += order.total_price
        context['total_price'] = total_price
        context['orders'] = Order.objects.filter(user_id=self.request.user.id)
        return context


def add_to_order(request: HttpRequest):
    product_id = request.GET.get('product_id')
    count = int(request.GET.get('count'))
    if count>10 or count<1:
        count=1
    order = Order.objects.filter(product_id=product_id, user_id=request.user.id).first()
    if order:
        order.count += count
        order.total_price=order.product.original_price * order.count
        order.save()
    else:
        new_order = Order(user_id=request.user.id, product_id=product_id, count=count)
        new_order.total_price = new_order.product.original_price * count
        new_order.save()
    return HttpResponse('OK')


def delete_order(request:HttpRequest):
    product_id=request.GET.get('product_id')
    order=Order.objects.filter(user_id=request.user.id,product_id=product_id)
    order.delete()
    orders = Order.objects.filter(user_id=request.user.id)
    total_price = 0
    for order in orders:
        total_price += order.total_price
    context={
        'total_price':total_price,
        'orders':Order.objects.filter(user_id=request.user.id)
    }
    return render(request,'order_module/user_basket_component.html',context)


def change_count_order(request:HttpRequest):
    product_id = request.GET.get('product_id')
    status = request.GET.get('status')
    order = Order.objects.filter(user_id=request.user.id, product_id=product_id).first()
    if status=='increase':
        order.count+=1
        order.total_price=order.product.original_price * order.count
        order.save()
    if status=='decrease':
        if order.count==1:
            order.delete()
        else:
            order.count -= 1
            order.total_price = order.product.original_price * order.count
            order.save()
    orders = Order.objects.filter(user_id=request.user.id)
    total_price = 0
    for order in orders:
        total_price += order.total_price
    context = {
        'total_price': total_price,
        'orders': Order.objects.filter(user_id=request.user.id)
    }
    return render(request, 'order_module/user_basket_component.html', context)


