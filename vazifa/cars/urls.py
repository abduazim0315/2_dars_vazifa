from django.urls import path
from . import views

urlpatterns = [
    path('', views.all_cars),
    path('<int:id>/', views.one_car),
    path('about/', views.about),
]