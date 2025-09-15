from rest_framework import generics
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.exceptions import PermissionDenied
from .models import Product, ProductImage
from .serializers import ProductSerializer, ProductImageSerializer
from users.permissions import IsAdmin, IsModerator, IsUser


# =========================
# Продукты: список и создание
# =========================
class ProductListCreateView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]  # форма всегда видна в DRF

    def perform_create(self, serializer):
        user = self.request.user
        if not (user.is_authenticated and (user.is_moderator or user.is_admin)):
            raise PermissionDenied("Только модератор или админ могут создавать продукт")
        serializer.save()


# =========================
# Продукты: просмотр, редактирование, удаление
# =========================
class ProductDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def get_permissions(self):
        if self.request.method in ['PUT', 'PATCH', 'DELETE']:
            return [IsModerator()]  # редактировать и удалять могут только модератор/админ
        return [AllowAny()]  # просмотр доступен всем


# =========================
# Картинки для продуктов: отдельный эндпоинт
# =========================
class ProductImageCreateView(generics.CreateAPIView):
    queryset = ProductImage.objects.all()
    serializer_class = ProductImageSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        user = self.request.user
        if not (user.is_authenticated and (user.is_moderator or user.is_admin)):
            raise PermissionDenied("Только модератор или админ могут добавлять картинки")
        serializer.save()

from django.shortcuts import render, get_object_or_404
from .models import Product

def product_list(request):
    products = Product.objects.all()
    return render(request, 'products/product_list.html', {'products': products})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'products/product_detail.html', {'product': product})
