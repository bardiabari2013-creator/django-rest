from django.urls import path
from . import views

urlpatterns = [
    path('', views.report_case, name='report_case'), 
]