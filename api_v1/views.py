from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Category, Brand, Product, Review
from .serializers import CategorySerializer, BrandSerializer, ProductSerializer, ReviewSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    """Представление для работы с категориями товаров."""
    
    serializer_class = CategorySerializer
    queryset = Category.objects.all()

    def get_queryset(self):
        """Фильтрация категорий по имени."""
        qs = super().get_queryset()
        name = self.request.query_params.get('name')
        if name:
            qs = qs.filter(name__icontains=name)
        return qs

    def create(self, request, *args, **kwargs):
        many = isinstance(request.data, list)
        serializer = self.get_serializer(data=request.data, many=many)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

    def update(self, request, *args, **kwargs):
        many = isinstance(request.data, list)
        if many:
            instances = [Category.objects.get(pk=item['id']) for item in request.data]
            serializer = self.get_serializer(instances, data=request.data, many=True)
        else:
            instance = self.get_object()
            serializer = self.get_serializer(instance, data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response(serializer.data)

    def partial_update(self, request, *args, **kwargs):
        many = isinstance(request.data, list)
        if many:
            instances = [Category.objects.get(pk=item['id']) for item in request.data]
            serializer = self.get_serializer(instances, data=request.data, partial=True, many=True)
        else:
            instance = self.get_object()
            serializer = self.get_serializer(instance, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response(serializer.data)

    @action(detail=False, methods=['delete'], url_path='batch')
    def batch_delete(self, request):
        ids = request.query_params.get('ids')
        if not ids:
            return Response({'error': 'ids parameter required'}, status=status.HTTP_400_BAD_REQUEST)
        ids_list = [int(pk) for pk in ids.split(',')]
        self.queryset.filter(pk__in=ids_list).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class BrandViewSet(viewsets.ModelViewSet):
    """Представление для работы с брендами."""
    
    serializer_class = BrandSerializer
    queryset = Brand.objects.all()

    def get_queryset(self):
        """Фильтрация брендов по названию и стране."""
        qs = super().get_queryset()
        name = self.request.query_params.get('name')
        country = self.request.query_params.get('country')
        if name:
            qs = qs.filter(name__icontains=name)
        if country:
            qs = qs.filter(country__icontains=country)
        return qs

    def create(self, request, *args, **kwargs):
        many = isinstance(request.data, list)
        serializer = self.get_serializer(data=request.data, many=many)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

    def update(self, request, *args, **kwargs):
        many = isinstance(request.data, list)
        if many:
            instances = [Brand.objects.get(pk=item['id']) for item in request.data]
            serializer = self.get_serializer(instances, data=request.data, many=True)
        else:
            instance = self.get_object()
            serializer = self.get_serializer(instance, data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response(serializer.data)

    def partial_update(self, request, *args, **kwargs):
        many = isinstance(request.data, list)
        if many:
            instances = [Brand.objects.get(pk=item['id']) for item in request.data]
            serializer = self.get_serializer(instances, data=request.data, partial=True, many=True)
        else:
            instance = self.get_object()
            serializer = self.get_serializer(instance, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response(serializer.data)

    @action(detail=False, methods=['delete'], url_path='batch')
    def batch_delete(self, request):
        ids = request.query_params.get('ids')
        if not ids:
            return Response({'error': 'ids parameter required'}, status=status.HTTP_400_BAD_REQUEST)
        ids_list = [int(pk) for pk in ids.split(',')]
        self.queryset.filter(pk__in=ids_list).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class ProductViewSet(viewsets.ModelViewSet):
    """Представление для работы с товарами."""
    
    serializer_class = ProductSerializer
    queryset = Product.objects.all()

    def get_queryset(self):
        """Фильтрация товаров по категории, бренду, цене."""
        qs = super().get_queryset()
        category_id = self.request.query_params.get('category_id')
        brand_id = self.request.query_params.get('brand_id')
        price_min = self.request.query_params.get('price_min')
        price_max = self.request.query_params.get('price_max')
        name = self.request.query_params.get('name')
        
        if category_id:
            qs = qs.filter(category_id=category_id)
        if brand_id:
            qs = qs.filter(brand_id=brand_id)
        if price_min:
            qs = qs.filter(price__gte=price_min)
        if price_max:
            qs = qs.filter(price__lte=price_max)
        if name:
            qs = qs.filter(name__icontains=name)
        return qs

    def create(self, request, *args, **kwargs):
        many = isinstance(request.data, list)
        serializer = self.get_serializer(data=request.data, many=many)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

    def update(self, request, *args, **kwargs):
        many = isinstance(request.data, list)
        if many:
            instances = [Product.objects.get(pk=item['id']) for item in request.data]
            serializer = self.get_serializer(instances, data=request.data, many=True)
        else:
            instance = self.get_object()
            serializer = self.get_serializer(instance, data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response(serializer.data)

    def partial_update(self, request, *args, **kwargs):
        many = isinstance(request.data, list)
        if many:
            instances = [Product.objects.get(pk=item['id']) for item in request.data]
            serializer = self.get_serializer(instances, data=request.data, partial=True, many=True)
        else:
            instance = self.get_object()
            serializer = self.get_serializer(instance, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response(serializer.data)

    @action(detail=False, methods=['delete'], url_path='batch')
    def batch_delete(self, request):
        ids = request.query_params.get('ids')
        if not ids:
            return Response({'error': 'ids parameter required'}, status=status.HTTP_400_BAD_REQUEST)
        ids_list = [int(pk) for pk in ids.split(',')]
        self.queryset.filter(pk__in=ids_list).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class ReviewViewSet(viewsets.ModelViewSet):
    """Представление для работы с отзывами."""
    
    serializer_class = ReviewSerializer
    queryset = Review.objects.all()

    def get_queryset(self):
        """Фильтрация отзывов по товару и рейтингу."""
        qs = super().get_queryset()
        product_id = self.request.query_params.get('product_id')
        rating_min = self.request.query_params.get('rating_min')
        rating_max = self.request.query_params.get('rating_max')
        
        if product_id:
            qs = qs.filter(product_id=product_id)
        if rating_min:
            qs = qs.filter(rating__gte=rating_min)
        if rating_max:
            qs = qs.filter(rating__lte=rating_max)
        return qs

    def perform_create(self, serializer):
        """Сохраняет отзыв, подставляя авторизованного пользователя."""
        user = self.request.user if self.request.user.is_authenticated else None
        serializer.save(user=user)

    def create(self, request, *args, **kwargs):
        many = isinstance(request.data, list)
        serializer = self.get_serializer(data=request.data, many=many)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

    def update(self, request, *args, **kwargs):
        many = isinstance(request.data, list)
        if many:
            instances = [Review.objects.get(pk=item['id']) for item in request.data]
            serializer = self.get_serializer(instances, data=request.data, many=True)
        else:
            instance = self.get_object()
            serializer = self.get_serializer(instance, data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response(serializer.data)

    def partial_update(self, request, *args, **kwargs):
        many = isinstance(request.data, list)
        if many:
            instances = [Review.objects.get(pk=item['id']) for item in request.data]
            serializer = self.get_serializer(instances, data=request.data, partial=True, many=True)
        else:
            instance = self.get_object()
            serializer = self.get_serializer(instance, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response(serializer.data)

    @action(detail=False, methods=['delete'], url_path='batch')
    def batch_delete(self, request):
        ids = request.query_params.get('ids')
        if not ids:
            return Response({'error': 'ids parameter required'}, status=status.HTTP_400_BAD_REQUEST)
        ids_list = [int(pk) for pk in ids.split(',')]
        self.queryset.filter(pk__in=ids_list).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)