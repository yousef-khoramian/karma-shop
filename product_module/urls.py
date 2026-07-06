from django.urls import path
from . import views

urlpatterns = [
    path('', views.ProductListView.as_view(), name='product_list_page'),
    path('add-comment/', views.add_comment, name='add_comment_page'),
    path('<filter>', views.ProductListView.as_view(), name='product_list_filter_page'),
    path('<slug>/', views.ProductDetailView.as_view(), name='product_detail_page'),

]
