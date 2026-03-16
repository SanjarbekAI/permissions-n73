from django.contrib.auth.decorators import permission_required, login_required
from django.http import HttpResponse
from django.shortcuts import get_object_or_404

from article.models import Article


@login_required
@permission_required("article.view_article")
def article_list(request):
    return HttpResponse("Article list")


@login_required
@permission_required("article.delete_article")
def delete_article(request, pk):
    return HttpResponse("Article deleted")
