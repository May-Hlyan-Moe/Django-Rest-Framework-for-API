from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import generics
from .models import Item
from .serializers import ItemSerializer

# (a) function based view
@api_view(['GET'])
def hello_bangkok(request):
    return Response({"message": "Hello, Bangkok!"})

# (b) class based view
class HelloAPIView(APIView):
    def get (self, request):
        return Response({"message": "Hello, Bangkok Class!"})

# (c) generic view for item model -> viewset
class ItemListCreateView(generics.ListCreateAPIView):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer


class ItemRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer