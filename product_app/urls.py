from django.urls import path
from .views import *

urlpatterns = [
    
    path('', home, name='home'),

    path('category/', categoryAdd, name='categoryAdd'),
    path('category/edit/<int:id>/', categoryEdit, name='categoryEdit'),
    path('category/delete/<>int:id/', categoryDelete, name='categoryDelete'),

    path('product/', productAdd, name='productAdd'),
    path('product/edit/<int:id>/', productEdit, name='productEdit'),
    path('product/delete/<int:id>', productDelete, name='productDelete'),
]
