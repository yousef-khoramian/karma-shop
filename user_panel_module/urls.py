from django.urls import path
from . import views

urlpatterns = [
    path('', views.UserPanelView.as_view(), name='user_panel_page'),
    path('edit-pass/', views.UserPanelEditPassView.as_view(), name='user_panel_edit_pass_page')
]
