from django.urls import path
from . import views

app_name = 'cleaning'

urlpatterns = [
    path('', views.index, name='index'),
    path('orders/', views.order_list, name='order_list'),
    path('order/<int:order_id>/', views.order_detail, name='order_detail'),
    path('brigades/<int:pk>/', views.brigade_detail, name='brigade_detail'),
    path('clients/<int:pk>/', views.client_detail, name='client_detail'),
    
]
