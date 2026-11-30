from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet
from .models import Emprestimo
from .serializers import EmprestimoSerializer

class EmprestimoViewSet(ModelViewSet):
    queryset = Emprestimo.objects.select_related('leitor', 'livro').order_by('id')
    serializer_class = EmprestimoSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        filtro = self.request.query_params.get('status')
        if self.action == 'list' and filtro is not None:
            queryset = queryset.filter(status__iexact=filtro)
        return queryset

    @action(detail=False, methods=['get'])
    def ativos(self, request):
        queryset = self.get_queryset().filter(status=Emprestimo.Status.EMPRESTADO)
        return Response(self.get_serializer(queryset, many=True).data)
