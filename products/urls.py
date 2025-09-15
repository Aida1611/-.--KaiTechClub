from django.urls import path
from .views import ProductListCreateView, ProductDetailView
from . import views

urlpatterns = [
    # API маршруты
    path('api/', ProductListCreateView.as_view(), name='product_list_create_api'),
    path('api/<int:pk>/', ProductDetailView.as_view(), name='product_detail_api'),

    # HTML маршруты
    path('', views.product_list, name='product_list_html'),
    path('<int:pk>/detail/', views.product_detail, name='product_detail_html'),
]
