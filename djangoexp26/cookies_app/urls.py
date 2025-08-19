
from django.urls import path
from . import views  # Make sure this is properly imported

urlpatterns = [
    path('', views.home, name='home'),  # Route for the root URL

    path('addcart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),



    path('viewcart/', views.view_cart, name='view_cart'),
    path('clearcart/', views.clear_cart, name='clear_cart'),
]
from django.urls import path 
from .views import add_to_cart, view_cart, clear_cart 
urlpatterns = [ path('',view_cart,name='home'), 
path('addcart/', add_to_cart, name='add_to_cart'), 
path('viewcart/', view_cart, name='view_cart'), 
path('clearcart/', clear_cart, name='clear_cart'), 
] 