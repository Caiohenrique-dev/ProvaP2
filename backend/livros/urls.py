from django.urls import path
from .views import livro_lista, livro_detalhe

urlpatterns = [
    path('livros/', livro_lista, name='livro-lista'),
    path('livros/<int:pk>/', livro_detalhe, name='livro-detalhe'),
]
