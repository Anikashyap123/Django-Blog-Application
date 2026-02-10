from django.urls import path
from . import views as view

urlpatterns = [
   # path('', view.test),
    path('login/', view.user_login, name='login'),
    path('', view.signup, name='signup'),
    path('home/', view.home, name='home'),
    path('mypost/', view.myPost),
    path('newpost/', view.newpost),
    path('signout/', view.signout),
]
