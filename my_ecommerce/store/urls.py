from django.urls import path, include
from .views import product_list, user_registration, view_cart, remove_from_cart, checkout
from django.contrib.auth import views as auth_views

urlpatterns = [  
    path('cart/', view_cart, name='view_cart'),  
    path('remove/<int:item_id>/', remove_from_cart, name='remove_from_cart'),  
    path('checkout/', checkout, name='checkout'),  

    path('', product_list, name='product_list'),
    path('register/', user_registration, name='user_registration'),  # Add registration URL
    path('login/', auth_views.LoginView.as_view(), name='login'),  # Add login URL
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),  # Add logout URL
]
