from django.urls import path, include
from .views import (
    book_list,
    BookAPIView,
    BookListCreateGV,
    BookRetrieveUpdateDestroyGV,
    BookViewSet, 
    AuthorViewSet,
    GenreViewSet
)

from rest_framework.routers import DefaultRouter


# Router for ViewSets (Advanced DRF)
router = DefaultRouter()
router.register(r'book', BookViewSet, basename='book-vs')      
router.register(r'author', AuthorViewSet, basename='author-vs') 
router.register(r'genres', GenreViewSet, basename='genre-vs')   


urlpatterns = [
    # ---------------- TASK 1 ----------------
    # Function-Based View
    path('books-fbv/', book_list, name='book-fbv'),

    # ---------------- TASK 2 ----------------
    # APIView
    path('books-api-view/', BookAPIView.as_view(), name='book-api-view'),

    # Generic Class-Based Views
    path('books/', BookListCreateGV.as_view(), name='book-list'),
    path('books/<int:pk>/', BookRetrieveUpdateDestroyGV.as_view(), name='book-detail'),

    # ViewSets (Router URLs)
    path('', include(router.urls)),
]
