from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import Fundacion
from .serializers import FundacionSerializer

class FundacionViewSet(viewsets.ModelViewSet):
    queryset = Fundacion.objects.all()
    serializer_class = FundacionSerializer