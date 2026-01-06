from django.shortcuts import render
from rest_framework.generics import CreateAPIView,ListAPIView,DestroyAPIView, RetrieveAPIView,UpdateAPIView,RetrieveUpdateDestroyAPIView,RetrieveUpdateAPIView,RetrieveDestroyAPIView
from .models import Phone
from .serializer import PhoneSerializer

class ListPhoneAPIView(ListAPIView):
    queryset = Phone.objects.all()
    serializer_class = PhoneSerializer


class DetailPhoneAPIView(RetrieveAPIView):
    queryset = Phone.objects.all()
    serializer_class = PhoneSerializer


class UpdatePhoneAPIView(UpdateAPIView):
    queryset = Phone.objects.all()
    serializer_class = PhoneSerializer


class DeletePhoneAPIView(DestroyAPIView):
    queryset = Phone.objects.all()
    serializer_class = PhoneSerializer


class CreatePhoneAPIView(CreateAPIView):
    queryset = Phone.objects.all()
    serializer_class = PhoneSerializer


class CreateListAPIView(RetrieveUpdateAPIView):
    queryset = Phone.objects.all()
    serializer_class = PhoneSerializer


class DetailDeleteUpdateAPIView(RetrieveDestroyAPIView):
    queryset = Phone.objects.all()
    serializer_class = PhoneSerializer
    lookup_field = 'pk'


class CRUDPhoneAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Phone.objects.all()
    serializer_class = PhoneSerializer