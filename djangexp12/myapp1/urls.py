from django.urls import path 
from . import views 
urlpatterns = [ 
    path('', views.home, name='home'), 
    path('temppage',views.htmlproj,name="temppage"), 
] 