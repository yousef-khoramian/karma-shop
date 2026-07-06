from django.http import HttpRequest
from django.shortcuts import render
from django.views.generic import ListView, DetailView

from product_module.models import Product, DetailImage, ProductSpecification, ProductComment, ProductBrand, ProductColor


# Create your views here.


class ProductListView(ListView):
    model = Product
    template_name = 'product_module/product_list.html'
    paginate_by = 9

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        number_page_obj = context.get('page_obj').number
        pages_number = context.get('paginator').num_pages
        start_price = max(1, number_page_obj - 4)
        end_price = min(pages_number, number_page_obj + 5)
        if pages_number <= 10:
            custom_range = context.get('paginator').page_range
        else:
            custom_range = range(start_price, end_price + 1)
        context['custom_range'] = custom_range
        context['brands'] = ProductBrand.objects.filter(is_active=True)
        context['colors'] = ProductColor.objects.filter(is_active=True)
        return context

    def get_queryset(self):
        query = super().get_queryset()
        query = query.filter(is_active=True, in_future=False)
        check_brand = query.filter(brand__url_title=self.kwargs.get('filter'))
        check_color = query.filter(color__url_title=self.kwargs.get('filter'))
        filter = self.kwargs.get('filter')
        if filter:
            if check_brand:
                query = query.filter(brand__url_title=filter)
            else:
                if check_color:
                    query = query.filter(color__url_title=filter)
                else:
                    query = []

        search = self.request.GET.get('search')
        if search:
            query = query.filter(title__icontains=search)
        return query


class ProductDetailView(DetailView):
    model = Product
    template_name = 'product_module/product_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['detail_images'] = DetailImage.objects.filter(is_active=True, product_id=self.object.id)
        context['Specification'] = ProductSpecification.objects.filter(is_active=True,
                                                                       product_id=self.object.id).first()
        context['comments'] = ProductComment.objects.filter(product_id=self.object.id).order_by('-id')[:20]
        return context


def add_comment(request: HttpRequest):
    message = request.GET.get('message')
    product_id = int(request.GET.get('product_id'))
    new_comment = ProductComment(user_id=request.user.id, product_id=product_id, message=message)
    new_comment.save()
    context = {
        'comments': ProductComment.objects.filter(product_id=product_id).order_by('-id')[:20]
    }
    return render(request, 'product_module/product_comment_component.html', context)
