from django.urls import path
from .views import (
    hello_bangkok,
    HelloAPIView,
    ItemListCreateView,
    ItemRetrieveUpdateDestroyView,
)

urlpatterns = [
    path('fbv/', hello_bangkok),      # function based view
    path('cbv/', HelloAPIView.as_view()),   # class based view
    path('items/', ItemListCreateView.as_view()),     # generic view
    path('items/<int:pk>/', ItemRetrieveUpdateDestroyView.as_view()),
]