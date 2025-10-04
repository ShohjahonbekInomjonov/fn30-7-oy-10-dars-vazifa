from django.urls import path
from .views import CarAPIView, CarDetailAPIView, BrandAPIView, BrandDetailAPIView, ColorAPIView, ColorDetailAPIView, ColorCreateAPIView

urlpatterns = [
    path('cars/', CarAPIView.as_view()),
    path('cars/<int:pk>/', CarDetailAPIView.as_view()),
    path('brands/', BrandAPIView.as_view()),
    path('brands/<int:pk>/', BrandDetailAPIView.as_view()),
    path('colors/', ColorAPIView.as_view()),
    path("colors/create", ColorCreateAPIView.as_view()),
    path('colors/<int:pk>/', ColorDetailAPIView.as_view()),
]