from rest_framework import serializers
from .models import (UserProfile, Category,
                     SubCategory, Product, Rating,
                     ProductImage, Cart, CartItem)

from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password', 'phone_number')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user



class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class UserProfileListSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'first_name', 'last_name', 'avatar']


class UserProfileDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'


class UserProfileNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name', 'last_name']


class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'category_name', 'category_image']


class SubCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = SubCategory
        fields = ['subcategory_name']


class SubCategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubCategory
        fields = ['id', 'subcategory_name']


class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['product_image']


class ProductListSerializer(serializers.ModelSerializer):
    subcategory = SubCategorySerializer()
    product_photo = ProductImageSerializer(read_only=True, many=True)

    class Meta:
        model = Product
        fields = ['id', 'product_name', 'price', 'subcategory', 'product_photo']


class SubCategoryDetailSerializer(serializers.ModelSerializer):
    product_sub = ProductListSerializer(read_only=True, many=True)
    class Meta:
        model = SubCategory
        fields = ['subcategory_name', 'product_sub']


class CategoryDetailSerializer(serializers.ModelSerializer):
    category_sub = SubCategorySerializer(many=True, read_only=True)
    class Meta:
        model = Category
        fields = ['category_name', 'category_sub']


class RatingSerializer(serializers.ModelSerializer):
    user = UserProfileNameSerializer()
    created_date = serializers.DateField(format='%d-%m-%Y')
    class Meta:
        model = Rating
        fields = ['user', 'stars', 'text', 'created_date']


class ProductDetailSerializer(serializers.ModelSerializer):
    subcategory = SubCategorySerializer()
    product_photo = ProductImageSerializer(read_only=True, many=True)
    product_review = RatingSerializer(many=True, read_only=True)
    class Meta:
        model = Product
        fields = ['product_name', 'product_photo', 'price', 'subcategory', 'article',
                  'description', 'product_video', 'created_date', 'product_review']


class CartSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cart
        fields = '__all__'


class CartItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = '__all__'


