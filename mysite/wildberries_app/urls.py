from rest_framework import routers
from django.urls import path, include
from .views import (UserProfileListAPIView, UserProfileDetailView, CategoryListAPIView, CategoryDetailAPIView, SubCategoryListAPIView, SubCategoryDetailAPIView,
                    ProductListAPIView, ProductDetailAPIView, ProductImageViewSet, RatingViewSet,
                    CartViewSet, CartItemViewSet, RegisterView, LogoutView, LoginView)

router = routers.SimpleRouter()
router.register(r'product_image', ProductImageViewSet)
router.register(r'rating', RatingViewSet)
router.register(r'cart', CartViewSet)
router.register(r'cart_item', CartItemViewSet)


urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),

    path('user/', UserProfileListAPIView.as_view(), name='user_list'),
    path('user/<int:pk>', UserProfileDetailView.as_view(), name='user_detail'),
    path('product/', ProductListAPIView.as_view(), name='product_list'),
    path('product/<int:pk>/', ProductDetailAPIView.as_view(), name='product_detail'),
    path('category/', CategoryListAPIView.as_view(), name='category_list'),
    path('category/<int:pk>/', CategoryDetailAPIView.as_view(), name='category_detail'),
    path('subcategory/', SubCategoryListAPIView.as_view(), name='subcategory_list'),
    path('subcategory/<int:pk>/', SubCategoryDetailAPIView.as_view(), name='subcategory_detail'),
]