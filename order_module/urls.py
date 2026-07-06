from django.urls import path
from . import views

urlpatterns = [
    path('', views.UserBasketView.as_view(), name='user_basket_page'),
    path('add-to-order/',views.add_to_order, name='add_to_order_page'),
    path('delete-order/',views.delete_order, name='delete_order_page'),
    path('change-count-order/',views.change_count_order, name='change_count_order_page'),
]
