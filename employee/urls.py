from django.urls import path
from .views import homepage,indexpage,login_views,register_views,logout_views,contact_views,addemployee,showallemployees,update_view,delete_view

urlpatterns = [
    path('',indexpage,name="index"),
    path('home/',homepage,name="home"),
    path('login/',login_views,name="login"),
    path('register/',register_views,name="register"),
    path('contact/',contact_views,name="contact"),
    path('addemp/',addemployee,name="addemp"),
    path('showall/',showallemployees,name="showall"),
    path('update/<int:pk>/',update_view,name="update"),
    path('delete/<int:pk>/',delete_view,name="delete"),
    path('logout/',logout_views,name="logout"),
]