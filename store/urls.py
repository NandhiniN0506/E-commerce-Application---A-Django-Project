from django.urls import path
from  . import views

urlpatterns = [
    path('Collection/' , views.collection_display ,name = 'collection_list') , 
    path('product/' , views.product_display , name='product_list'),
    path('testing/' , views.testing , name = 'testing')
]