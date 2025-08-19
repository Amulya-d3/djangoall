from django.urls import path
from . import views
urlpatterns = [
    path('',views.home,name='home'),
    path('first',views.firstpage,name="pg1"),
    path('second',views.secondpage,name="pg2"),
    path('temp',views.template,name='temp'),
]