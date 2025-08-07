from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('',views.homepage,name='Index'),
    path('aboutus',views.aboutUs,name='aboutus'),
    path('service',views.service,name='service'),
    path('contactus',views.contactus,name='contactus'),
    path('add',views.addition,name='add'),
]