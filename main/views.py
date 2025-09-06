from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from .models import HoneyProduct

# Для админки - карточки товаров
@staff_member_required
def product_cards(request):
    products = HoneyProduct.objects.filter(is_active=True).order_by('-is_featured', '-created_at')
    return render(request, 'admin/product_cards.html', {
        'products': products
    })

# Для основного сайта
def index(request):
    return render(request, 'main/index.html')

def about(request):
    return render(request, 'main/about.html')

def excursions(request):
    return render(request, 'main/excursions.html')

def delivery(request):
    return render(request, 'main/delivery.html')

def products(request):
    # Здесь можно тоже выводить товары, но для обычных пользователей
    products = HoneyProduct.objects.filter(is_active=True)
    return render(request, 'main/products.html', {'products': products})

def contacts(request):
    return render(request, 'main/contacts.html')

