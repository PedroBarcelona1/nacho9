from django.urls import path
from . import views
 
urlpatterns = [path('', views.apppage, name='apppage'),  
path('products/', views.products_view, name='products_list'),
path('<slug:slug>/', views.person_detail, name = 'person_detail'),
 
]



