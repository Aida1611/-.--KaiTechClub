from rest_framework import serializers
from .models import Product, ProductImage


# =========================
# Сериализатор для изображений продукта
# =========================
class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ("id", "product", "image")
        read_only_fields = ("id",)


# =========================
# Сериализатор для продукта
# =========================
class ProductSerializer(serializers.ModelSerializer):
    # Существующие изображения (только для чтения)
    images = ProductImageSerializer(many=True, read_only=True)

    # Новые изображения для загрузки (только для записи)
    uploaded_images = serializers.ListField(
        child=serializers.ImageField(max_length=100000, allow_empty_file=False, use_url=True),
        write_only=True,
        required=False
    )

    class Meta:
        model = Product
        fields = (
            "id",
            "title",
            "description",
            "price",
            "images",
            "uploaded_images",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("id", "images", "created_at", "updated_at")

    def create(self, validated_data):
        # Достаём загруженные изображения, если есть
        uploaded_images = validated_data.pop("uploaded_images", [])

        # Создаём продукт
        product = Product.objects.create(**validated_data)

        # Создаём связанные изображения
        for image in uploaded_images:
            ProductImage.objects.create(product=product, image=image)

        return product

    def update(self, instance, validated_data):
        # Если пришли новые изображения, добавляем их
        uploaded_images = validated_data.pop("uploaded_images", [])

        # Обновляем поля продукта
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()

        # Создаём новые ProductImage
        for image in uploaded_images:
            ProductImage.objects.create(product=instance, image=image)

        return instance
