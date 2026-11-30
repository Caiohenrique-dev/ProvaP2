from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import SimpleRouter
from leitores.views import LeitorViewSet
from emprestimos.views import EmprestimoViewSet

router = SimpleRouter()
router.register('leitores', LeitorViewSet)
router.register('emprestimos', EmprestimoViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('livros.urls')),
    path('api/', include(router.urls)),
]
