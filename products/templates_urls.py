from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='product_list'),  # веб-страница со списком
    path('<int:pk>/', views.product_detail, name='product_detail'),  # детальная страница
]
