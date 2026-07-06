from django.urls import path
from . import views

urlpatterns = [
    path('', views.ArticleListView.as_view(), name='article_list_page'),
    path('<slug>', views.ArticleDetailView.as_view(), name='article_detail_page'),
    path('add-comment/', views.add_comment, name='article_add_comment_page'),
]
