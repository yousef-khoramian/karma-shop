from django.http import HttpRequest
from django.shortcuts import render
from django.views.generic import ListView, DetailView

from article_module.models import Article, ArticleComment


# Create your views here.


class ArticleListView(ListView):
    model = Article
    template_name = 'article_module/article_list_page.html'
    paginate_by = 9

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        page_obj = context.get('page_obj').number
        num_pages = context.get('paginator').num_pages
        start = max(1, page_obj - 4)
        end = min(num_pages, page_obj + 5)
        if num_pages > 10:
            custom_range = range(start, end + 1)
        else:
            custom_range=context.get('paginator').page_range
        context['custom_range'] = custom_range
        return context

    def get_queryset(self):
        query = super().get_queryset()
        query = query.filter(is_active=True)
        search=self.request.GET.get('search')
        print(search)
        if search:
            query=query.filter(title__icontains=search)
        return query


class ArticleDetailView(DetailView):
    model = Article
    template_name = 'article_module/article_detail_page.html'

    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['comment_count']=ArticleComment.objects.filter(article_id=self.object.id).count()
        context['comments']=ArticleComment.objects.filter(article_id=self.object.id,parent=None)
        return context


def add_comment(request:HttpRequest):
    article_id=request.GET.get('article_id')
    parent_id=request.GET.get('parent_id')
    message=request.GET.get('message')
    new_comment=ArticleComment(user_id=request.user.id,article_id=article_id,message=message,parent_id=parent_id)
    new_comment.save()
    context={
        'comment_count':ArticleComment.objects.filter(article_id=article_id).count(),
        'comments':ArticleComment.objects.filter(article_id=article_id,parent=None)
    }
    return render(request,'article_module/article_comment_component.html',context)