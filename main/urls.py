from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('about/', views.about, name='about'),
    path('excursions/', views.excursions, name='excursions'),
    path('delivery/', views.delivery, name='delivery'),
    path('products/', views.products, name='products'),
    path('contacts/', views.contacts, name='contacts'),
    path('admin/honey-cards/', views.product_cards, name='honey_cards'),
]