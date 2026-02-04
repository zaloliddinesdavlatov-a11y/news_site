
from .models import News , Category
from django.shortcuts import render, get_object_or_404




def home_page_view(request):
    categories = Category.objects.all()
    news = News.objects.all()
    context = {
        'categories':categories,
        'news':news
    }
    return render(request, 'index.html', context)
