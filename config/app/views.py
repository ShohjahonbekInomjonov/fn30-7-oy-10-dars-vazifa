from .models import Brand, Color, Car
from .serializers import BrandSerializer, ColorSerializer, CarSerializer
from rest_framework import generics
from rest_framework.permissions import BasePermission, SAFE_METHODS, IsAuthenticated, IsAdminUser


class ReadOnly(BasePermission):
    def has_permission(self, request, view):
        return request.method in SAFE_METHODS


class ColorAPIView(generics.ListCreateAPIView):
    queryset = Color.objects.order_by('-id')
    serializer_class = ColorSerializer
    permission_classes = [IsAuthenticated & ReadOnly]

    

class ColorCreateAPIView(generics.CreateAPIView):
    queryset = Color.objects.all()
    serializer_class = ColorSerializer
    permission_classes = [IsAdminUser]
        


class ColorDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Color.objects.all()
    serializer_class = ColorSerializer
    permission_classes = [IsAdminUser]



class BrandAPIView(generics.ListCreateAPIView):
    queryset = Brand.objects.order_by('-id')
    serializer_class = BrandSerializer
    permission_classes = [IsAuthenticated | ReadOnly]


class BrandDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Brand.objects.all()
    serializer_class = BrandSerializer
    permission_classes = [IsAdminUser]



class CarAPIView(generics.ListCreateAPIView):
    queryset = Car.objects.order_by('-id')
    serializer_class = CarSerializer
    permission_classes = [IsAuthenticated]


class CarDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Car.objects.all()
    serializer_class = CarSerializer
    permission_classes = [IsAdminUser]





# class ColorAPIview(generics.GenericAPIView,
#                    mixins.ListModelMixin,
#                    mixins.CreateModelMixin,
#                    mixins.RetrieveModelMixin,
#                    mixins.UpdateModelMixin,
#                    mixins.DestroyModelMixin):
#     queryset = Color.objects.all()
#     serializer_class = ColorSerializer

#     def get(self, request, *args, **kwargs):
#         if not self.kwargs.get('pk'):
#             return self.list(request, *args, **kwargs)
#         return self.retrieve(request, *args, **kwargs)
    
#     def post(self, request, *args, **kwargs):
#         return self.create(request, *args, **kwargs)
    
#     def put(self, request, *args, **kwargs):
#         return self.update(request, *args, **kwargs)
    
#     def delete(self, request, *args, **kwargs):
#         return self.destroy(request, *args, **kwargs)




# class BrandAPIView(generics.GenericAPIView,
#                    mixins.ListModelMixin,
#                    mixins.CreateModelMixin,
#                    mixins.RetrieveModelMixin,
#                    mixins.UpdateModelMixin,
#                    mixins.DestroyModelMixin):
#     queryset = Brand.objects.all()
#     serializer_class = BrandSerializer

#     def get(self, request, *args, **kwargs):
#         if not self.kwargs.get('pk'):
#             return self.list(request, *args, **kwargs)
#         return self.retrieve(request, *args, **kwargs)
    
#     def post(self, request, *args, **kwargs):
#         return self.create(request, *args, **kwargs)
    
#     def put(self, request, *args, **kwargs):
#         return self.update(request, *args, **kwargs)
    
#     def delete(self, request, *args, **kwargs):
#         return self.destroy(request, *args, **kwargs)


# class CarAPIview(generics.GenericAPIView, 
#                  mixins.ListModelMixin,
#                  mixins.CreateModelMixin,
#                  mixins.RetrieveModelMixin,
#                  mixins.UpdateModelMixin,
#                  mixins.DestroyModelMixin):
#     queryset = Car.objects.all()
#     serializer_class = CarSerializer

#     def get(self, request, *args, **kwargs):
#         if not self.kwargs.get('pk'):
#             return self.list(request, *args, **kwargs)
#         return self.retrieve(request, *args, **kwargs)
    
#     def post(self, request, *args, **kwargs):
#         return self.create(request, *args, **kwargs)
    
#     def put(self, request, *args, **kwargs):
#         return self.update(request, *args, **kwargs)
    
#     def delete(self, request, *args, **kwargs):
#         return self.destroy(request, *args, **kwargs)