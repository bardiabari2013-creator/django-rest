from django.urls import path
from .views import *
urlpatterns = [
    path('index',index),
    path('portfolio-details',portfoliodetails),
    path('services-details',servicedetails),
    path('starter-page',starter),
    path('blog-details',blogdetails),
    path('blog',blogs),
    ]